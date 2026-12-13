"""Pass 12941 (Claude track).
 (1) Axion-mass / top-mass relation in the GS corner: v = c_m mu0/(g_A q) (soft tachyonic mass c_m M_SS, D-term with FI = 0), f_a = v/N_DW,
     g_A^2 = 4 pi/alpha_A^-1 with alpha_A^-1 = 150-220 (Pass 12938), N_DW = 5 for A's (3,1,-1/3)+2(3,2,1/6) content (corrects Pass 12937, which
     omitted N_DW), c_m in [0.3, 1], q = 1.
 (2) Inflaton eta problem: with SUSY broken at mu0, a generic scalar inflaton has m ~ m_soft ~ mu0; eta = m^2/(3 H^2) at H <= 6e6.
     Hubble-induced displacement of the PQ field to relax isocurvature: phi_I^2 ~ c H^2/(g q)^2 with the FI = 0 D-term, so phi_I/v ~ H/m << 1.
 (3) Correction table: our mu0 (MSbar zero, NNLO-calibrated, Pass 12940) vs Lambda_lambda = 2 Lambda_V from the linear Buttazzo fit.
 (4) Joint likelihood: dark energy (Pass 12929: Z_CPL/Z_LCDM = e^-2.16, Z_HDbound/Z_LCDM = e^0.30), neutrino-mass tension in LCDM-like
     backgrounds (Sum = 0.0588 at z = 2-3 sigma, DESI DR2 2503.14744; relieved in w0wa), n_s per background (2512.05108), prescription I vs II.
 (5) B' radion: displacement <= 5e-7 M_P (Pass 12939); log-uniform prior on displacement over [1e-10, 1] M_P, or adiabatic suppression.
usage: py -3 analysis/toe_pass12941_round.py"""
import io, contextlib, json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
mu0f = G3["mu0"]

# ---- (1)
rel = {}
for Mt in (172.40, 172.56, 172.71, 172.80, 173.00):
    m0 = mu0f(Mt, a3=0.1180); band = []
    for aA in (150, 220):
        g = math.sqrt(4 * math.pi / aA)
        for cm in (0.3, 1.0):
            fa = cm * m0 / g / 5
            band.append(5.69e12 / fa)
    rel[str(Mt)] = dict(mu0=m0, m_a_ueV=[min(band), max(band)])
    print(f"(1) M_t {Mt}: mu0 {m0:.2e} -> m_a = {min(band):.0f}-{max(band):.0f} ueV (N_DW 5, alpha_A^-1 150-220, c_m 0.3-1)")
res["ma_Mt_relation"] = rel
res["ma_scaling"] = "m_a = 5.69 ueV x 1e12 GeV x N_DW g_A q /(c_m mu0(M_t)); log10 m_a rises 1.46 per GeV of M_t"

# ---- (2)
H = 6e6; mu0 = 3.33e10
res["eta"] = dict(eta_generic=mu0 ** 2 / (3 * H ** 2), mass_suppression_needed=mu0 / (0.1 * H), phi_I_over_v=H / mu0)
print(f"(2) generic inflaton with soft mass mu0: eta = {mu0 ** 2 / (3 * H ** 2):.0e}; it must be shift-protected, m_inf <~ 0.1 H, i.e. "
      f"{mu0 / (0.1 * H):.0e} below m_soft; Hubble-displaced PQ field phi_I/v ~ H/m ~ {H / mu0:.0e}: no isocurvature relief")

# ---- (3) correction table
tab = {}
for Mt in (172.0, 172.3, 172.5, 172.7, 173.0, 173.34):
    ours = math.log10(mu0f(Mt, a3=0.1180)); fit = 9.5 - 1.0 * (Mt - 173.34) + 0.7 * (125.2 - 125.15) + 0.3 * (0.1180 - 0.1184) / 0.0007 + math.log10(2)
    tab[str(Mt)] = dict(ours=ours, fit_Lambda_lambda=fit, correction_dex=ours - fit)
    print(f"(3) M_t {Mt}: log10 mu0 ours {ours:.2f}, fit (2 Lambda_V) {fit:.2f}, correction {ours - fit:+.2f} dex")
res["correction_table"] = tab

# ---- (4) joint likelihood
def gavg(lo, hi, m, s, n=600):
    xs = np.linspace(lo, hi, n); return float(np.mean(np.exp(-0.5 * ((xs - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))))
fc = json.load(open(os.path.join(ROOT, "data", "toe_pass12932_round.json")))["critical"]["fraction_fine"]
LII = lambda m, s: (1 - fc) * gavg(0.955, 0.9649, m, s) + fc * gavg(0.967, 0.980, m, s)
LI = lambda m, s: gavg(0.950, 0.990, m, s)
ZL, ZC, ZHD = 1.0, math.exp(-2.16), math.exp(0.30); thr = 1 / (0.5 * 0.036 + 0.5)
lc, wc = (0.9737, 0.0025), (0.9638, 0.0038)
joint = {}
for z in (0.0, 2.0, 2.5, 3.0):
    Lnu = math.exp(-z * z / 2)
    ZI = 0.5 * ZL * Lnu * LI(*lc) + 0.5 * ZC * 1.0 * LI(*wc)
    ZII = ZHD * Lnu * LII(*lc)   # II (non-phantom thawing) keeps the LCDM-like neutrino tension
    odds_w = (ZC * 1.0) / (ZL * Lnu)
    joint[f"z {z}"] = dict(BF_I_II=ZI / ZII * thr, odds_w0wa_over_LCDM=odds_w)
    print(f"(4) neutrino tension {z} sigma: odds w0wa:LCDM (DE + neutrino) = {odds_w:.2f}; BF(I : II) with CMB-SPA+DESI n_s = {ZI / ZII * thr:.0f}")
res["joint"] = joint

# ---- (5) B' radion
p_lu = (math.log10(5e-7) + 10) / 10
res["Bprime_radion_factor"] = [p_lu, 1.0]
print(f"(5) B' radion: P(displacement <= 5e-7 M_P | log-uniform over 1e-10..1) = {p_lu:.2f}; with adiabatic suppression up to 1 -> factor {p_lu:.2f}-1.0")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12941_round.json"), "w"), indent=1)
print("wrote data/toe_pass12941_round.json")
