"""Pass 12741 (Claude track): quartic-zero programme, round after 12740.
 (1) One axion for A and B'?  Can completion A's QCD axion (230 ueV, f_a = mu0) be B''s quintessence-coupled light boson?
     (a) abundance: pre-inflation misalignment Omega h^2 = 0.12 (f_a/9e11)^1.165 theta^2 F(theta) vs the needed fraction;
     (b) radiative naturalness: whatever sector sets m(phi) contributes dV ~ beta^2 Lambda^4/(16 pi^2) to the quintessence potential
         (Pass 12740 logic, now applied to the heavy sector, not the light field): field-theory PQ (Lambda ~ f_a), QCD (Lambda_QCD),
         hidden ALP (Lambda_h); and the geometric loophole f_a = f_a(phi) with no radial mode (decay constant set by the modulus = quintessence).
 (2) Why the axino would be light in the hybrid: minimum gravitino mass given m_soft ~ 1e10 GeV (any mediation, M_mess >= sqrt F), sequestering
     needed, KSVZ Yukawa needed for a loop-induced m_axino <= 0.75 MeV, the implied KSVZ quark mass, and the evidence cost (log prior on y).
 (3) B' light-boson cosmology: Pass 12725 partially-coupled solver at f = 0.5 and f = 0.19 (beta rescaled), plus wave (Jeans) suppression
     scale k_J for m in the Pass 12740 window: does wave suppression touch S8 scales?
 (4) Tidal streams: dark-matter-only fifth force strength 2 beta^2 (Amendola convention) for the coupled fraction, against the
     Kesden-Kamionkowski Sagittarius bound (~10% of gravity; 4% sensitivity) and CMB+DESI coupled-quintessence analyses.
 (5) Ternary memory/links: optimal number of levels vs SNR (Gaussian-noise PAM, uncoded); where 3 levels is optimal; GDDR7 PAM3 3b/2sym
     efficiency; packing ternary weights into binary memory (5 trits per byte).
 (+) evidence table update; dark-dimension species scale vs mu0.
usage: py -3 analysis/explore_pass12741_round.py"""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, brentq
from scipy.special import erfc

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
MPl_eV = 2.435e27; H0_eV = 1.44e-33; MPl = 2.435e18  # GeV
mu0 = 2.48e10

# ---------------------------------------------------------------- (1) one axion?
def F_anh(th):
    return math.log(math.e / (1 - th ** 2 / math.pi ** 2)) ** 1.167
def omega_mis(fa, th):
    return 0.12 * (fa / 9e11) ** 1.165 * th ** 2 * F_anh(th)
need = {}
for frac in (0.19, 0.5):
    th = brentq(lambda t: omega_mis(mu0, t) - 0.12 * frac, 0.1, math.pi - 1e-12)
    need[frac] = dict(theta=th, theta_over_pi=th / math.pi)
lam_cap = (16 * math.pi ** 2 * MPl_eV ** 2 * H0_eV ** 2 / 0.1 ** 2) ** 0.25  # eV, beta = 0.1
sectors = {"field-theory PQ radial mode (Lambda ~ f_a)": mu0 * 1e9, "QCD (Lambda ~ 0.2 GeV, also breaks EP via nucleon masses)": 0.2e9}
over = {k: (v / lam_cap) ** 4 for k, v in sectors.items()}
# hidden ALP: m = Lambda_h^2 / f, Lambda_h <= lam_cap -> f <= lam_cap^2 / m; DM fraction from misalignment
def alp_omega(m, f, th=1.0):  # standard ultralight ALP misalignment estimate (Hui et al. 2017 scaling)
    return 0.12 * (m / 1e-22) ** 0.5 * (f / 1e17) ** 2 * th ** 2
alp = []
for m in (5e-21, 1e-18, 1e-12, 1e-6, 2.3e-4):
    fmax = lam_cap ** 2 / m / 1e9  # GeV
    alp.append(dict(m_eV=m, f_max_GeV=fmax, omega_max=alp_omega(m, fmax, math.pi)))
res["one_axion"] = dict(theta_needed=need, Lambda_cap_eV=lam_cap, overshoot=over, hidden_alp=alp,
                        verdict="a QCD axion cannot be B''s coupled component if m(phi) comes from any field-theory sector: the PQ radial mode "
                                "overshoots the quintessence potential by ~2e84 and a phi-dependent Lambda_QCD by ~1e40 (and violates EP); a hidden ALP "
                                "whose confining scale obeys the cap cannot be the dark matter (Omega << 1e-10). Only loophole: a geometric decay "
                                "constant f(phi) set by the quintessence modulus itself (no radial mode); then rho ~ m n ~ n/f(phi), EP-safe. "
                                "Even then 50% needs theta_i = 0.94 pi (19% needs theta_i = 0.77 pi). Unification is not generic.")
print(f"(1) misalignment at f_a = mu0: 19% needs theta = {need[0.19]['theta_over_pi']:.2f} pi, 50% needs {need[0.5]['theta_over_pi']:.3f} pi; "
      f"heavy-sector cap Lambda < {lam_cap:.2e} eV; overshoot PQ {over[list(over)[0]]:.0e}, QCD {over[list(over)[1]]:.0e}; "
      "hidden ALP max Omega/Omega_DM: " + ", ".join(f"m={r['m_eV']:.0e}: {r['omega_max']/0.12:.0e}" for r in alp))

# ---------------------------------------------------------------- (2) light axino
msoft = 1e10; a4pi = 0.04 / (4 * math.pi)
F_min = (msoft / a4pi) ** 2                          # gauge mediation with M_mess = sqrt(F): m_soft = (alpha/4pi) sqrt(F)
m32_min = F_min / (math.sqrt(3) * MPl)               # GeV
m_ax = 0.75e-3                                      # GeV, Pass 12740 at T_R = 1e4
eps_seq = m_ax / m32_min
y_soft = math.sqrt(16 * math.pi ** 2 * m_ax / msoft)  # loop: m_axino ~ y^2/(16 pi^2) m_soft (A-term insertion)
y_amsb = math.sqrt(16 * math.pi ** 2 * m_ax / m32_min)
MQ_max = y_soft * mu0
y_min = 2000 / mu0                                  # KSVZ quark above ~2 TeV (LHC)
p_y = math.log10(y_soft / y_min) / math.log10(1 / y_min)
tau32 = 6.58e-25 / (m32_min ** 3 / (4 * math.pi * MPl ** 2) * 193 / 384 * 4)  # rough, all channels
hyb_new = 0.034 * p_y
res["light_axino"] = dict(m32_min_GeV=m32_min, sequestering_eps=eps_seq, y_max_soft=y_soft, y_max_amsb=y_amsb, M_KSVZ_max_GeV=MQ_max,
                          y_min=y_min, p_y=p_y, gravitino_lifetime_s=tau32, evidence_hybrid_axino=hyb_new,
                          verdict="m_soft ~ 1e10 GeV forces m_3/2 >= 2e6 GeV for any mediation (M_mess >= sqrt F); an MeV axino needs the PQ sector "
                                  "sequestered to <= 3e-10 AND a KSVZ Yukawa y <= 3e-6, i.e. KSVZ quarks lighter than ~90 TeV -- a coloured state far "
                                  "below the soft scale. Log prior on y gives P ~ 0.23; hybrid+axino evidence 0.034 -> ~0.008, back near hybrid+bino")
print(f"(2) m_3/2 >= {m32_min:.1e} GeV (tau ~ {tau32:.0e} s); sequestering <= {eps_seq:.0e}; y <= {y_soft:.1e} (soft loop), {y_amsb:.1e} (AMSB); "
      f"KSVZ quark <= {MQ_max/1e3:.0f} TeV; P(y) = {p_y:.2f}; hybrid+axino evidence -> {hyb_new:.4f}")

# ---------------------------------------------------------------- (3) B' light-boson cosmology
src = open(os.path.join(HERE, "explore_pass12725_round.py"), encoding="utf-8").read()
blk = src.split("# ======================================================================= (2)")[1].split("ref = model(")[0]
G = {"np": np, "math": math, "solve_ivp": solve_ivp, "fsolve": fsolve}
exec(blk, G)
model, chi2 = G["model"], G["chi2"]
ref = model(1e-6, 0.0, 0.0)[3]
chi2_L = chi2(-1, 0)
pts = []
for f, beta in ((0.5, 0.1), (0.5, 0.2), (0.5, 0.3), (0.19, 0.16), (0.19, 0.3), (0.19, 0.45), (1.0, 0.1)):
    for lam in (0.9, 1.1, 1.3):
        try:
            w0, wa, wmin, dm = model(lam, beta, f)
        except Exception:
            continue
        pts.append(dict(f=f, beta=beta, lam=lam, w0=w0, wa=wa, chi2=chi2(w0, wa), sigma8_ratio=dm / ref))
best = {}
for p in pts:
    k = f"f={p['f']}"
    if k not in best or p["chi2"] < best[k]["chi2"]:
        best[k] = p
kJ = []
for m in (5e-21, 1e-20, 1e-18, 1e-12):
    kJ.append(dict(m_eV=m, kJ_hMpc=66.5 * (0.31 * 0.68 ** 2 / 0.12) ** 0.25 * (m / 1e-22) ** 0.5))  # Hu-Barkana-Gruzinov, today
res["Bprime_light_boson_fit"] = dict(points=pts, best=best, chi2_LCDM=chi2_L, jeans=kJ,
                                     verdict="wave suppression sets in at k_J >= 470 h/Mpc for m >= 5e-21 eV: far below S8 scales (k <~ 1), so the "
                                             "light-boson identity changes nothing at the background/S8 level; the coupled-fluid fit stands")
for k, p in best.items():
    print(f"(3) best {k}: beta {p['beta']}, lambda {p['lam']}: w0 {p['w0']:.3f}, wa {p['wa']:.3f}, chi2 {p['chi2']:.2f} (LCDM {chi2_L:.2f}), sigma8 ratio {p['sigma8_ratio']:.3f}")
print("(3) Jeans k (h/Mpc): " + ", ".join(f"m={r['m_eV']:.0e}: {r['kJ_hMpc']:.0f}" for r in kJ))

# ---------------------------------------------------------------- (4) streams
st = []
for f, beta in ((0.5, 0.1), (0.5, 0.2), (0.5, 0.3), (0.19, 0.16), (1.0, 0.1)):
    force = 2 * beta ** 2           # extra attraction between coupled particles / gravity
    eff = f * force                 # acceleration of a coupled particle by the host halo (only the coupled fraction sources it)
    st.append(dict(f=f, beta=beta, force_coupled=force, host_extra=eff, vs_KK_0p1=eff / 0.1, vs_sens_0p04=eff / 0.04))
res["streams"] = dict(rows=st, KK06="~10% of gravity excluded (Sgr leading arm lost); simulated sensitivity ~4%",
                      caveat="the bound assumes the satellite's stars sit in a coupled-DM halo; in B' only fraction f is coupled, so the satellite "
                             "differential acceleration is ~ f * f_sat * 2 beta^2; Keselman et al. dispute strong-force regime",
                      verdict="beta = 0.1, f = 0.5: host-induced extra force 1% of gravity, 4x below KK06 sensitivity; beta = 0.2 reaches 4%; "
                              "streams cap beta <~ 0.2 for f = 0.5, the same region the DESI fit uses at most -- a near-term but not decisive test")
# trade-off: DESI gain tracks f*beta, stream force tracks f*2beta^2 = 2(f beta)^2/f
pts_ok = [dict(f=p["f"], beta=p["beta"], lam=p["lam"], chi2=p["chi2"], host_extra=p["f"] * 2 * p["beta"] ** 2) for p in pts
          if p["chi2"] < 4 and p["f"] * 2 * p["beta"] ** 2 <= 0.04]
res["streams"]["joint_ok"] = pts_ok
res["streams"]["tradeoff"] = "DESI gain ~ f beta ~ 0.1; stream force = 2 (f beta)^2 / f = 0.02/f -> for the best chi2 ~1.8 a 19% component needs ~8% of gravity (near the KK 10% line), while f = 1 needs 2%; a 19% component survives only at chi2 ~3.2 (force 3.4%)"
print("(4) chi2 < 4 and host force <= 4%: " + str([(q['f'], q['beta'], q['lam'], round(q['chi2'], 2), round(q['host_extra'], 3)) for q in pts_ok]))
for r in st:
    print(f"(4) f {r['f']}, beta {r['beta']}: coupled-coupled force {r['force_coupled']:.3f} G, host extra {r['host_extra']:.3f} (KK 10%: x{r['vs_KK_0p1']:.2f}, sens 4%: x{r['vs_sens_0p04']:.2f})")

# ---------------------------------------------------------------- (5) levels vs SNR
def ser(L, snr):  # uncoded PAM with equal spacing, average power normalised; snr = Es/N0-like (signal power / noise variance)
    d = math.sqrt(3 * snr / (L ** 2 - 1))  # half-spacing / sigma for unit-variance noise
    return 2 * (1 - 1 / L) * 0.5 * erfc(d / math.sqrt(2))
def goodput(L, snr):
    p = ser(L, snr)
    return math.log2(L) * (1 - p) if p < 1 else 0.0
opt = []
for snr_db in range(6, 31, 2):
    snr = 10 ** (snr_db / 10)
    # best L such that symbol error rate <= 1e-12 (memory-class reliability, uncoded)
    ok = [L for L in range(2, 33) if ser(L, snr) <= 1e-12]
    opt.append(dict(snr_dB=snr_db, L_max_1e12=max(ok) if ok else 1))
band3 = [r["snr_dB"] for r in opt if r["L_max_1e12"] == 3]
snr_L = {L: 10 * math.log10(brentq(lambda s: ser(L, s) - 1e-12, 1, 1e6)) for L in (2, 3, 4, 8, 16)}
res["levels"] = dict(table=opt, snr_needed_dB=snr_L, gddr7_eff=1.5 / math.log2(3), trits_per_byte_eff=5 * math.log2(3) / 8,
                     verdict="at memory-class error rates 3 levels is optimal only in a 2.7 dB window (SNR 21.3-24.0 dB); above it 4+ levels win, "
                             "below it binary; GDDR7 PAM3 sits there (1.5 b/symbol, 94.6% of log2 3); ternary weights pack 5 trits/byte at 99.1%, "
                             "so native ternary storage cells buy density only via levels-per-cell, where flash already uses 8-16 levels")
print(f"(5) SNR for SER 1e-12: " + ", ".join(f"L={L}: {v:.1f} dB" for L, v in snr_L.items()) +
      f"; GDDR7 eff {1.5/math.log2(3):.3f}; 5 trits/byte {5*math.log2(3)/8:.4f}")

# ---------------------------------------------------------------- (+) dark dimension species scale vs mu0
dd = []
for invR_eV in (1e-2, 1e-1, 1.0):
    Ms = (MPl ** 2 * invR_eV * 1e-9 / (2 * math.pi)) ** (1 / 3)
    dd.append(dict(inv_R_eV=invR_eV, M_star_GeV=Ms, ratio_to_mu0=Ms / mu0))
invR_for_mu0 = 2 * math.pi * mu0 ** 3 / MPl ** 2 * 1e9  # eV
res["dark_dimension_vs_mu0"] = dict(rows=dd, inv_R_needed_eV=invR_for_mu0,
                                    verdict="M_* = mu0 would need 1/R ~ 16 keV (R ~ 12 pm), far from the micron dark dimension; the "
                                            "1e9-1e10 GeV species scale is a near-miss by 30-40x, not a coincidence")
print("(+) dark dimension M_*: " + ", ".join(f"1/R={r['inv_R_eV']} eV: {r['M_star_GeV']:.1e} GeV ({r['ratio_to_mu0']:.3f} mu0)" for r in dd) +
      f"; M_* = mu0 needs 1/R = {invR_for_mu0:.1e} eV")

res["evidence_W15"] = {"A-escape": 0.0565, "Bprime": 0.0545, "hybrid+axino (light-axino cost)": hyb_new, "hybrid+bino": 0.006}
print("(+) evidence at W = 15: " + ", ".join(f"{k}: {v:.4f}" for k, v in res["evidence_W15"].items()))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12741_round.json"), "w"), indent=1, default=float)
