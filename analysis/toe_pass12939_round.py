"""Pass 12939 (Claude track): does the string corner of Passes 12936-12938 survive cosmology, and is mu0 calibrated?
 (1) A's pre-inflation axion needs low-scale inflation (isocurvature, H_I <~ 0.9e7 GeV (f_a/1e11)^0.408, order of magnitude); in sequestered LVS at
     M_SS = mu0 the volume modulus has m_V ~ mu0 >> H_I, so it is displaced only by delta ~ (H_I/m_V)^2 M_P: energy fraction at oscillation
     ~ (delta/M_P)^2/3, growing as T_osc/T until decay at T_d ~ 1.7e5 GeV. Delta N_eff ~ 4.4 B_aa f_dec (order), B_aa ~ 0.4 (n_H = 2, Z = 1).
     Prior art: Cicoli-Hebecker-Jaeckel-Wittner JHEP09(2022)198 (isocurvature -> low-scale inflation in LVS; fast Higgs decay); Ho-Takahashi-Yin
     1901.01240 (adiabatic suppression for m < H). Unsequestered (m_V ~ 1e6-1e7 ~ H_I) for comparison.
 (3) Affleck-Dine along L H_u: n_B/s ~ 1e-10 (m_nu1/1e-9 eV)^-1 (T_R/1e6 GeV) (Fujii-Hamaguchi-Yanagida hep-ph/0102187, order) -> m_nu1 for T_R.
 (4) B' analogue: its radion (m >= 5 meV, Pass 12915) is light; misalignment Omega h^2 ~ 0.1 (m/1e-22 eV)^(1/2) (phi/1e17 GeV)^2 bounds the
     displacement phi.
 (5) mu0 calibration against the NNLO fit log10 Lambda_I = 9.5 + 0.7 (M_h - 125.15) - 1.0 (M_t - 173.34) + 0.3 (alpha_s - 0.1184)/0.0007
     (Buttazzo et al. 1307.3536), used by Unwin 2609.28740.
usage: py -3 analysis/toe_pass12939_round.py"""
import io, contextlib, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
MP = 2.435e18; mu0 = 3.33e10

# ---- (1)
rows = {}
for fa in (1e10, 3.3e10, 7e10):
    HI = 0.9e7 * (fa / 1e11) ** 0.408
    for lab, mV, Td in (("sequestered", mu0, 1.7e5), ("unsequestered W0=1", 3.9e6, 0.38)):
        d = min(1.0, (HI / mV) ** 2)
        frac0 = d * d / 3
        Tosc = (90 / (math.pi ** 2 * 228.75)) ** 0.25 * math.sqrt(mV * MP)
        fdec = min(1.0, frac0 * Tosc / Td)
        dN = 4.4 * 0.4 * fdec
        rows[f"f_a {fa:.1e}, {lab}"] = dict(H_I_max=HI, m_V=mV, displacement=d, frac_at_decay=fdec, dNeff=dN)
        print(f"(1) f_a {fa:.1e} -> H_I <= {HI:.1e}; {lab}: m_V {mV:.1e}, delta/M_P {d:.1e}, modulus fraction at decay {fdec:.1e}, Delta N_eff ~ {dN:.1e}")
res["moduli_under_isocurvature"] = rows

# ---- (3) Affleck-Dine
ad = {}
for TR in (1e6, 1e8, 1e9):
    m1 = 1e-9 * (1e-10 / 8.7e-11) * (TR / 1e6)
    ad[f"{TR:.0e}"] = m1
    print(f"(3) Affleck-Dine (L H_u): T_R = {TR:.0e} GeV needs m_nu1 ~ {m1:.1e} eV")
res["affleck_dine_mnu1"] = ad
res["sum_mnu_NO_min"] = 0.0588

# ---- (4) B' radion displacement
for m in (5e-3, 1e-2):
    phi = 1e17 * (1 / ((m / 1e-22) ** 0.5)) ** 0.5 * (0.12 / 0.1) ** 0.5
    res[f"Bprime_radion_m{m}"] = dict(phi_max_GeV=phi, phi_over_MP=phi / MP)
    print(f"(4) B' radion m = {m} eV: displacement must be <= {phi:.1e} GeV = {phi / MP:.0e} M_P (else it overcloses)")

# ---- (5) calibration
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
mu0f = G3["mu0"]
fit = lambda Mt, a, Mh=125.15: 9.5 + 0.7 * (Mh - 125.15) - 1.0 * (Mt - 173.34) + 0.3 * (a - 0.1184) / 0.0007
cal = {}
for Mt, a in ((173.34, 0.1184), (172.71, 0.1180), (172.52, 0.1180)):
    ours = math.log10(mu0f(Mt, a3=a)); f = fit(Mt, a, 125.2)
    cal[f"{Mt}, {a}"] = dict(ours=ours, fit=f, diff=ours - f)
    print(f"(5) M_t {Mt}, alpha_s {a}: our log10 mu0 = {ours:.2f}, Buttazzo fit {f:.2f} (difference {ours - f:+.2f} dex)")
sl = (math.log10(mu0f(172.81, a3=0.118)) - math.log10(mu0f(172.61, a3=0.118))) / 0.2
cal["slope_at_172p71"] = sl
print(f"(5) our slope d log10 mu0/dM_t at 172.71 = {sl:.2f} (fit: -1.0, linearised at 173.34)")
res["calibration"] = cal
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12939_round.json"), "w"), indent=1)
print("wrote data/toe_pass12939_round.json")
