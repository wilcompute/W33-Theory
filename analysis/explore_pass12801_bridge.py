r"""Pass 12801: the W33-link bridge -- what the truncation law + the W33 spin-40 collective rotor imply for real couplings.
(1) One-loop SM running of alpha_1 (GUT norm), alpha_2, alpha_3 from M_Z to the GUT and Planck scales; electromagnetic combination
    1/alpha_em = 1/alpha_Y + 1/alpha_2 above the electroweak scale (alpha_1 = (5/3) alpha_Y).
(2) Law: a U(1) link of spin S at pure ring exchange has alpha_link = 1/(2 pi S) per unit link charge; a field with physical charge Y = n q0
    couples with g' = g_link/q0, so 1/alpha_Y = 2 pi S q0^2.  SU(2) quantum link in the rank-n SO(5) irrep: 1/alpha_2 = (pi/2) sqrt(n(n+3)).
(3) W33 rotor (parallel track, parity_w33_reciprocal_lock_20261208/W33_ROTOR.md): spin-1 carriers on the 40 W33 points with isotropic exchange on
    the 240 edges -> exact spin-40 ground multiplet (dimension 81 = 3^4), gap 10 J.  So S = 40 natively (spin-1/2 carriers would give S = 20).
Outputs the lattice-scale targets and the charge quantum q0 / SO(5) label n each would require.  Interpretive; one loop; no thresholds.
usage: py -3 analysis/explore_pass12801_bridge.py"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; a_em = 1 / 127.951; s2 = 0.23122; a_s = 0.1180
aY = a_em / (1 - s2); a2 = a_em / s2; a1 = 5 / 3 * aY
b = dict(a1=41 / 10, a2=-19 / 6, a3=-7.0)
inv0 = dict(a1=1 / a1, a2=1 / a2, a3=1 / a_s)
scales = dict(GUT_1e16=1e16, Mpl_reduced=2.435e18, Mpl=1.221e19)
run = {}
for nm, mu in scales.items():
    t = np.log(mu / MZ); r = {k: inv0[k] - b[k] / (2 * np.pi) * t for k in inv0}
    r["aY"] = 5 / 3 * r["a1"]; r["a_em"] = r["aY"] + r["a2"]; run[nm] = r
run["MZ"] = dict(inv0, aY=5 / 3 * inv0["a1"], a_em=1 / a_em)
link = {}
for S in (40, 20):
    L = 2 * np.pi * S
    link[f"S{S}"] = dict(inv_alpha_link=L, q0_for_Y_at_Mpl=float(np.sqrt(run["Mpl_reduced"]["aY"] / L)), q0_for_Y_at_GUT=float(np.sqrt(run["GUT_1e16"]["aY"] / L)),
                         inv_aY_q0_half=L / 4, inv_aY_q0_third=L / 9, inv_aY_q0_sixth=L / 36)
def n_for(inv_a2):
    from scipy.optimize import brentq
    return float(brentq(lambda n: np.pi / 2 * np.sqrt(n * (n + 3)) - inv_a2, 0.1, 500))
su2 = {nm: n_for(run[nm]["a2"]) for nm in ("GUT_1e16", "Mpl_reduced", "Mpl")}
out = dict(running_inverse_couplings=run, link=link, su2_rank_n_required=su2, su2_n40_inv_alpha=float(np.pi / 2 * np.sqrt(40 * 43)))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12801_bridge.json"), "w"), indent=1)
print("1/alpha at scale:      a1(GUT)   a2      a3      aY      a_em")
for nm in ("MZ", "GUT_1e16", "Mpl_reduced", "Mpl"):
    r = run[nm]; print("%-12s  %7.2f %7.2f %7.2f %7.2f %7.2f" % (nm, r["a1"], r["a2"], r["a3"], r["aY"], r["a_em"]))
for k, v in link.items(): print(k, {kk: round(vv, 3) for kk, vv in v.items()})
print("SU(2) SO(5)-label n required:", {k: round(v, 1) for k, v in su2.items()}, " n=40 gives 1/alpha_2 =", round(out["su2_n40_inv_alpha"], 2))
# matching scale: where the SM hypercharge coupling equals the W33-rotor value for each charge quantum
bY = 5 / 3 * b["a1"]; match = {}
for S in (40, 20):
    for q0 in (1.0, 0.5, 1 / 3, 1 / 6):
        target = 2 * np.pi * S * q0 ** 2; t = (run["MZ"]["aY"] - target) * 2 * np.pi / bY; mu = MZ * np.exp(t)
        inside = bool(MZ < mu < 1.221e19)
        a2m = inv0["a2"] - b["a2"] / (2 * np.pi) * t; a3m = inv0["a3"] - b["a3"] / (2 * np.pi) * t
        match[f"S{S}_q0_{q0:.4f}"] = dict(target_inv_aY=target, log10_mu_GeV=float(np.log10(mu)) if mu > 0 else None, physical_window=inside,
                                          inv_a2_there=float(a2m), inv_a3_there=float(a3m))
out["matching_scale"] = match
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12801_bridge.json"), "w"), indent=1)
for k, v in match.items(): print(k, "1/aY target %.2f  log10 mu %.2f  in [MZ,MPl]: %s  1/a2 %.1f 1/a3 %.1f" % (v["target_inv_aY"], v["log10_mu_GeV"], v["physical_window"], v["inv_a2_there"], v["inv_a3_there"]))
# Triality compensation: for every SM Weyl field, Yhat = Y + t/3 (t = colour triality) lies in (1/2)Z, while Ytilde = Y + t/3 - d/2
# (d = 1 for SU(2) doublets) lies in Z.  So a U(1) link coupled to Yhat with the colour Z3 centre carrying t/3 has flux quantum q0 = 1/2
# (U(3) = [SU(3) x U(1)]/Z3 structure); absorbing the SU(2) centre as well would give q0 = 1.
from fractions import Fraction as F
fields = {"Q_L": (F(1, 6), 1, 1), "u^c": (F(-2, 3), -1, 0), "d^c": (F(1, 3), -1, 0), "L": (F(-1, 2), 0, 1), "e^c": (F(1), 0, 0), "H": (F(1, 2), 0, 1), "nu^c": (F(0), 0, 0)}
tri = {}
for nm, (Y, t, d) in fields.items():
    yh = Y + F(t, 3); yt = yh - F(d, 2)
    tri[nm] = dict(Y=str(Y), triality=t, doublet=d, six_Y_mod6=int((6 * Y) % 6), rhs_mod6=int((-2 * t + 3 * d) % 6),
                   Yhat=str(yh), Yhat_half_integral=bool((2 * yh).denominator == 1), Ytilde=str(yt), Ytilde_integral=bool(yt.denominator == 1))
out["triality_compensation"] = tri
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12801_bridge.json"), "w"), indent=1)
for nm, v in tri.items(): print("%-5s Y=%5s t=%2d d=%d  6Y mod 6=%d  (-2t+3d) mod 6=%d  Yhat=%5s half-int:%s  Ytilde=%5s int:%s" % (nm, v["Y"], v["triality"], v["doublet"], v["six_Y_mod6"], v["rhs_mod6"], v["Yhat"], v["Yhat_half_integral"], v["Ytilde"], v["Ytilde_integral"]))
