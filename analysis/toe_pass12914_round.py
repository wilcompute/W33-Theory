"""Pass 12914 (Claude track).
 (1) A haloscope for the 200-330 ueV gap (48-80 GHz): radiometer scaling from CADEx's projection (g <~ 1.5e-13 GeV^-1 at 370 ueV, 3 months,
     arXiv:2206.02980) for a dielectric/KID setup at fixed magnet, area and boost: P_sig ~ g^2 B^2 A beta^2 rho / m_a, quantum-limited T_sys ~ nu,
     bandwidth ~ m_a, so g_lim ~ sqrt(T_sys m_a) dnu^(1/4) beta^-1 B^-1 A^-1/2 t^-1/4. Required g: 0.4 g_KSVZ (pre-inflation A) or 0.18 g_KSVZ
     (post-inflation, 19% of DM). Output: the boost x field x sqrt(area) gain, or time, needed per tuning step, and the number of steps to
     scan 200-330 ueV with a 2% resonant bandwidth.
 (2) B's dark-dimension coupling prior anchored to the literature range (Montero-Vafa-Valenzuela lambda ~ 1e-3 to 1e-1, later work to 1e-4;
     Pass 12707): surviving lambda in [1e-4, 2.3e-3].
 (3) A's m_t factor |d log10 mu0 / dM_t| over the 2025 input grid (M_t = 172.56 / 172.80, alpha_s = 0.1180 / 0.1183).
 (4) Toponium-corrected (172.80 +- 0.26, arXiv:2603.28865) vs direct (172.56 +- 0.31, PDG) top mass: A's axion-mass band and haloscope coverage
     for each, and for an equal mixture (the two are interpretations of the same data, not independent measurements).
usage: py -3 analysis/toe_pass12914_round.py   (~1 min)"""
import json, math, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
# (1)
gK = lambda m: 3.92e-16 * m
cadex = 1.5e-13; m0 = 370.0
rows = []
for m in (200.0, 230.0, 265.0, 330.0):
    r = m / m0
    g_same = cadex * math.sqrt(r * r) * r ** 0.25                         # T_sys ~ m, P ~ 1/m -> sqrt(T m) ~ m; bandwidth^(1/4) ~ m^(1/4)
    for lab, frac in (("pre-inflation", 0.4), ("post-inflation", 0.4 * math.sqrt(0.19))):
        need = frac * gK(m); gain = g_same / need
        rows.append(dict(m_ueV=m, case=lab, g_same_apparatus=g_same, g_needed=need, gain_beta_B_sqrtA=gain, time_factor=gain ** 4))
steps = math.ceil(math.log(330 / 200) / math.log(1.02))
for x in rows:
    print(f"(1) {x['m_ueV']:.0f} ueV {x['case']:15s}: CADEx-like reach {x['g_same_apparatus']:.1e}, needed {x['g_needed']:.1e} GeV^-1 -> "
          f"x{x['gain_beta_B_sqrtA']:.1f} in beta B sqrt(A) (or x{x['time_factor']:.0f} in time) per step")
print(f"(1) scanning 200-330 ueV with 2% bandwidth: {steps} tuning steps")
res["haloscope_concept"] = dict(rows=rows, steps=steps)
# (2)
lit = {"MVV [1e-3, 1e-1]": math.log10(2.3e-3 / 1e-3) / 2, "MVV extended [1e-4, 1e-1]": math.log10(23) / 3, "ledger [1e-4, 1]": math.log10(23) / 4}
print("(2) B' coupling-range factor: " + "; ".join(f"{k}: {v:.2f}" for k, v in lit.items()))
res["range_factor"] = lit
# (3) + (4)
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src, G3)
mu0 = G3["mu0"]
grid = {}
for Mt in (172.56, 172.80):
    for a_s in (0.1180, 0.1183):
        lo, hi = mu0(Mt - 0.1, a3=a_s), mu0(Mt + 0.1, a3=a_s)
        grid[f"{Mt}|{a_s}"] = dict(mu0=mu0(Mt, a3=a_s), dlog=abs(math.log10(hi) - math.log10(lo)) / 0.2)
        print(f"(3) M_t = {Mt}, alpha_s = {a_s}: mu0 = {grid[f'{Mt}|{a_s}']['mu0']:.2e}, |d log10 mu0/dM_t| = {grid[f'{Mt}|{a_s}']['dlog']:.3f}")
res["A_mt_factor"] = grid
dls = 513.0
rng = np.random.default_rng(12914); n = 1_000_000
band = {}
for lab, (Mt, sMt) in (("toponium 172.80(26)", (172.80, 0.26)), ("direct 172.56(31)", (172.56, 0.31))):
    c = math.log10(grid[f"{Mt}|0.118"]["mu0"]) + dls * 0.0001                # alpha_s central 0.1181
    s = math.hypot(grid[f"{Mt}|0.118"]["dlog"] * sMt, dls * 0.0007)
    band[lab] = 230.0 * 2.476e10 / 10 ** rng.normal(c, s, n)
band["equal mixture"] = np.concatenate([band["toponium 172.80(26)"][: n // 2], band["direct 172.56(31)"][: n // 2]])
cov = {}
for lab, ma in band.items():
    alpha = (ma >= 20) & (ma <= 200); cad = (ma >= 330) & (ma <= 460); bread = ma >= 1000; gap = (ma > 200) & (ma < 330)
    cov[lab] = dict(median=float(np.median(ma)), p16=float(np.percentile(ma, 16)), p84=float(np.percentile(ma, 84)), ALPHA=float(alpha.mean()),
                    CADEx=float(cad.mean()), BREAD=float(bread.mean()), gap=float(gap.mean()), any=float((alpha | cad | bread).mean()))
    print(f"(4) {lab:20s}: m_a {cov[lab]['median']:.0f} ueV (68% {cov[lab]['p16']:.0f}-{cov[lab]['p84']:.0f}); ALPHA {cov[lab]['ALPHA']:.0%}, CADEx {cov[lab]['CADEx']:.0%}, "
          f"BREAD {cov[lab]['BREAD']:.0%}, gap {cov[lab]['gap']:.0%}; any planned {cov[lab]['any']:.0%}")
res["A_axion_by_Mt"] = cov
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12914_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12914_round.json")
