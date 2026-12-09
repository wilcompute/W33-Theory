r"""Pass 12802: two-loop robustness of the W33 unification scale, and what the W33 links predict at M_Z.
SM RGEs for alpha_i^{-1} (GUT normalisation alpha_1 = (5/3) alpha_Y) at two loops with the top Yukawa:
  d alpha_i / dt = (b_i/2pi) alpha_i^2 + (alpha_i^2/(8 pi^2)) sum_j b_ij alpha_j - d_i alpha_i^2 y_t^2/(32 pi^3),    t = ln mu
  b = (41/10, -19/6, -7); b_ij = [[199/50, 27/10, 44/5], [9/10, 35/6, 12], [11/10, 9/2, -26]]; d = (17/10, 3/2, 2)
  d y_t/dt = y_t/(16 pi^2) [ 9/2 y_t^2 - 8 g3^2 - 9/4 g2^2 - 17/20 g1^2 ]     (one loop, sufficient here)
Inputs at M_Z: 1/alpha_em = 127.951, sin^2 theta_W = 0.23122, alpha_s = 0.1180, y_t(M_Z) ~ 0.99 (MSbar m_t ~ 163 GeV).
(1) mu_* where 1/alpha_Y = 2 pi 40 (1/2)^2 = 62.832, at one and two loops, and alpha_2^{-1}, alpha_3^{-1} there.
(2) Conjectural consequence: if alpha_2^{-1}(mu_*) = alpha_3^{-1}(mu_*) = (pi/2) sqrt(27*30) (rank-27 links), run down and predict sin^2 theta_W(M_Z),
    alpha_s(M_Z), 1/alpha_em(M_Z) given 1/alpha_Y(M_Z) as the only low-energy input (mu_* is fixed by it).
usage: py -3 analysis/explore_pass12802_twoloop.py"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; a_em = 1 / 127.951; s2 = 0.23122; a_s0 = 0.1180; yt0 = 0.99
a1 = 5 / 3 * a_em / (1 - s2); a2 = a_em / s2
b = np.array([41 / 10, -19 / 6, -7.0]); B = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12.0], [11 / 10, 9 / 2, -26.0]]); dY = np.array([17 / 10, 3 / 2, 2.0])
def rhs(t, y, loops):
    a = y[:3]; yt = y[3]
    da = b / (2 * np.pi) * a ** 2
    if loops == 2: da = da + a ** 2 / (8 * np.pi ** 2) * (B @ a) - dY * a ** 2 * yt ** 2 / (32 * np.pi ** 3)
    g1s, g2s, g3s = 4 * np.pi * a
    dyt = yt / (16 * np.pi ** 2) * (4.5 * yt ** 2 - 8 * g3s - 2.25 * g2s - 0.85 * g1s)
    return np.concatenate([da, [dyt]])
def solve(loops, y0, t0, t1):
    return solve_ivp(rhs, [t0, t1], y0, args=(loops,), rtol=1e-10, atol=1e-13, dense_output=True)
target = 2 * np.pi * 40 * 0.25
res = {}
for loops in (1, 2):
    s = solve(loops, [a1, a2, a_s0, yt0], 0.0, np.log(1.22e19 / MZ))
    f = lambda t: 5 / 3 / s.sol(t)[0] - target          # 1/alpha_Y = (5/3)/alpha_1
    tst = brentq(f, 20, 39); al = s.sol(tst)
    res[f"{loops}loop"] = dict(log10_mu_star=float(np.log10(MZ * np.exp(tst))), inv_a2=float(1 / al[1]), inv_a3=float(1 / al[2]), inv_aY=float(5 / 3 / al[0]))
# conjectural prediction: alpha_2 = alpha_3 = (pi/2) sqrt(810) at mu_*; run down (two loops) with alpha_1 fixed by its own value at mu_*
inv27 = np.pi / 2 * np.sqrt(27 * 30); pred = {}
for loops in (1, 2):
    tst = np.log(10 ** res[f"{loops}loop"]["log10_mu_star"] / MZ)
    # need y_t at mu_*: take it from the upward run
    s_up = solve(loops, [a1, a2, a_s0, yt0], 0.0, tst); yt_star = s_up.y[3, -1]
    s_dn = solve(loops, [5 / 3 / target, 1 / inv27, 1 / inv27, yt_star], tst, 0.0)
    aM = s_dn.y[:3, -1]; inv_aY = 5 / 3 / aM[0]; inv_a2 = 1 / aM[1]
    pred[f"{loops}loop"] = dict(inv_aY_MZ=float(inv_aY), inv_a2_MZ=float(inv_a2), alpha_s_MZ=float(aM[2]), sin2thetaW_MZ=float(inv_a2 / (inv_aY + inv_a2)), inv_alpha_em_MZ=float(inv_aY + inv_a2))
out = dict(target_inv_aY=target, mu_star=res, rank27_value=float(inv27), prediction_if_rank27=pred, measured=dict(sin2thetaW=s2, alpha_s=a_s0, inv_alpha_em=127.951))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12802_twoloop.json"), "w"), indent=1)
for k, v in res.items(): print(k, "mu_* = 10^%.3f GeV   1/a2 %.2f  1/a3 %.2f  (1/aY %.3f)" % (v["log10_mu_star"], v["inv_a2"], v["inv_a3"], v["inv_aY"]))
print("rank-27 value (pi/2) sqrt(810) = %.3f" % inv27)
for k, v in pred.items(): print(k, "prediction: sin2thetaW(MZ) %.4f (0.23122)  alpha_s(MZ) %.4f (0.1180)  1/alpha_em(MZ) %.2f (127.95)" % (v["sin2thetaW_MZ"], v["alpha_s_MZ"], v["inv_alpha_em_MZ"]))
