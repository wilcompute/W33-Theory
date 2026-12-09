r"""Pass 12810: (1) is the Z3-phase halving phi_d ~ phi_l/2, phi_u ~ phi_d/2 robust to quark-mass uncertainties?  (2) seesaw scale from the
threshold spectrum: m_nu ~ y^2 v^2 / M with M = M_H (doublet exotics, 8.8e13 GeV) or M_V.
(1) Monte Carlo over running masses at M_Z (Xing, Zhang, Zhou 2012; asymmetric errors taken as Gaussian with the larger side):
    u 1.38(42) MeV, c 0.638(84) GeV, t 172.1(1.2) GeV, d 2.82(48) MeV, s 57(18) MeV, b 2.86(16) GeV.
(2) v = 174 GeV; atmospheric scale sqrt(Delta m^2_31) = 0.0501 eV.
usage: py -3 analysis/explore_pass12810_phases_seesaw.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def phase(m):
    s = np.sqrt(np.sort(m)); a = s.mean(); best = None
    for perm in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
        sp = s[list(perm)]; b = sum(sp[k] * np.exp(-2j * np.pi * k / 3) for k in range(3)) / 3; ph = np.angle(b)
        if np.allclose(a + 2 * abs(b) * np.cos(ph + 2 * np.pi * np.arange(3) / 3), sp, rtol=1e-8):
            v = ph % (2 * np.pi / 3)
            if best is None or v < best: best = v
    return best
rng = np.random.default_rng(11); N = 20000
up = np.column_stack([rng.normal(1.38, 0.42, N), rng.normal(638, 84, N), rng.normal(172100, 1200, N)])
dn = np.column_stack([rng.normal(2.82, 0.48, N), rng.normal(57, 18, N), rng.normal(2860, 160, N)])
ok = (up > 0).all(1) & (dn > 0).all(1)
phl = 2 / 9 + 0 * np.arange(N)
pu = np.array([phase(m) for m in up[ok]]); pd = np.array([phase(m) for m in dn[ok]])
rd = pd / (2 / 9); ru = pu / pd
def ci(x): return [float(np.percentile(x, 16)), float(np.median(x)), float(np.percentile(x, 84))]
v = 174.0; atm = 0.0501
see = {nm: dict(M_GeV=M, m_nu_eV_y1=v ** 2 / M * 1e9, y_for_atm=float(np.sqrt(atm * 1e-9 * M) / v)) for nm, M in (("M_H", 8.8e13), ("M_V", 6.7e15))}
out = dict(phase_down=ci(pd), phase_up=ci(pu), ratio_down_over_lepton=ci(rd), ratio_up_over_down=ci(ru), seesaw=see)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12810_phases_seesaw.json"), "w"), indent=1)
print("phi_d/phi_l 68%% interval: %.3f [%.3f, %.3f]   phi_u/phi_d: %.3f [%.3f, %.3f]" % (out["ratio_down_over_lepton"][1], out["ratio_down_over_lepton"][0], out["ratio_down_over_lepton"][2], out["ratio_up_over_down"][1], out["ratio_up_over_down"][0], out["ratio_up_over_down"][2]))
for k, s_ in see.items(): print("seesaw at %s = %.1e GeV: m_nu = %.3f eV (y=1); y for 0.05 eV = %.3f" % (k, s_["M_GeV"], s_["m_nu_eV_y1"], s_["y_for_atm"]))
# ---- prediction of the lightest mass from the two heavier ones, given the hypothesised phase
from scipy.optimize import brentq
def predict_lightest(m2, m3, phi):
    # sqrt(m_k) = a(1 + 2 r cos(phi + 2 pi k/3)); find a, r reproducing the two heavier masses, return the third
    best = None
    for k2, k3 in [(1, 2), (2, 1), (0, 1), (1, 0), (0, 2), (2, 0)]:
        c2, c3 = np.cos(phi + 2 * np.pi * k2 / 3), np.cos(phi + 2 * np.pi * k3 / 3)
        R = np.sqrt(abs(m2 / m3))
        # (1 + 2 r c2) = R (1 + 2 r c3)  ->  r = (R - 1) / (2 (c2 - R c3))
        den = 2 * (c2 - R * c3)
        if abs(den) < 1e-12: continue
        r = (R - 1) / den; a = np.sqrt(m3) / (1 + 2 * r * c3)
        if r <= 0 or a <= 0: continue
        k1 = 3 - k2 - k3; s1 = a * (1 + 2 * r * np.cos(phi + 2 * np.pi * k1 / 3))
        if s1 > 0 and s1 ** 2 < m2 and (best is None or s1 ** 2 > 0): best = s1 ** 2
    return best
md_pred = predict_lightest(57.0, 2860.0, 1 / 9); mu_pred = predict_lightest(638.0, 172100.0, 1 / 18)
# uncertainty from heavier masses
md_mc = [predict_lightest(rng.normal(57, 18), rng.normal(2860, 160), 1 / 9) for _ in range(4000)]
mu_mc = [predict_lightest(rng.normal(638, 84), rng.normal(172100, 1200), 1 / 18) for _ in range(4000)]
md_mc = np.array([x for x in md_mc if x]); mu_mc = np.array([x for x in mu_mc if x])
out["predictions"] = dict(m_d_MeV=dict(central=md_pred, ci68=[float(np.percentile(md_mc, 16)), float(np.percentile(md_mc, 84))], measured="2.82(48)"),
                          m_u_MeV=dict(central=mu_pred, n_mc_solutions=int(len(mu_mc)), measured="1.38(42)"))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12810_phases_seesaw.json"), "w"), indent=1, default=float)
print("phi_d = 1/9:  m_d(M_Z) predicted %.2f MeV [%.2f, %.2f]  vs measured 2.82(48)" % (md_pred, *out["predictions"]["m_d_MeV"]["ci68"]))
print("phi_u = 1/18: no positive circulant solution from (m_c, m_t) at the central values" if mu_pred is None else "phi_u = 1/18: m_u predicted %.2f MeV" % mu_pred)
