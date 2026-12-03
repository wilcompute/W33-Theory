r"""Pass 12785 (2): two-loop SM running below v_R and its effect on the left-right unification scale and the proton-lifetime proxy.
SM segment: two-loop gauge (GUT-normalised b_ij) with one-loop top Yukawa feedback (-y_t^2 terms), y_t(M_Z) from M_t = 172.8 GeV.
LR segment: one loop (b = 7, -7/3, -7/3, -7; parity-symmetric minimal content).  Compare with all-one-loop.
usage: py -3 analysis/explore_pass12785_lr2loop.py"""
import json, os, math
import numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; aem_inv = 127.95; s2w = 0.23122; a3 = 0.1179
g = lambda ainv: math.sqrt(4 * math.pi / ainv)
g1, g2, g3 = g((3 / 5) * aem_inv * (1 - s2w)), g(aem_inv * s2w), g(1 / a3)
yt0 = 0.9369                                                         # MSbar top Yukawa at M_Z (approx for M_t = 172.8)
b1 = np.array([41 / 10, -19 / 6, -7]); B2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]); cY = np.array([17 / 10, 3 / 2, 2])
def rhs(t, y, two):
    gs = y[:3]; yt = y[3]; k = 1 / (16 * math.pi ** 2)
    dg = k * b1 * gs ** 3
    if two: dg += k * k * gs ** 3 * (B2 @ (gs ** 2) - cY * yt ** 2)
    dyt = k * yt * (4.5 * yt ** 2 - 17 / 20 * gs[0] ** 2 - 9 / 4 * gs[1] ** 2 - 8 * gs[2] ** 2)
    return np.concatenate([dg, [dyt]])
bLR = np.array([7.0, -7 / 3, -7 / 3, -7.0])
out = {}
for two in (False, True):
    best = None
    for vR in np.logspace(9, 11.5, 501):
        sol = solve_ivp(rhs, [0, math.log(vR / MZ)], [g1, g2, g3, yt0], args=(two,), rtol=1e-10, atol=1e-12)
        G1, G2, G3 = sol.y[:3, -1]; i1, i2, i3 = [4 * math.pi / x ** 2 for x in (G1, G2, G3)]
        aBL = ((5 / 3) * i1 - i2) / (2 / 3); inv = np.array([aBL, i2, i2, i3])
        dt = (inv[1] - inv[3]) / ((bLR[1] - bLR[3]) / (2 * math.pi))
        if dt <= 0: continue
        invU = inv - bLR / (2 * math.pi) * dt; mis = invU[0] - invU[1]
        if best is None or abs(mis) < abs(best[0]): best = (mis, vR, vR * math.exp(dt), invU[1])
    mis, vR, MU, aUi = best
    tau = (MU ** 4) / ((1 / aUi) ** 2 * 0.938 ** 5) * 6.58e-25 / 3.15e7
    out["two_loop_SM" if two else "one_loop"] = dict(v_R=vR, M_U=MU, alpha_U_inv=aUi, tau_p_years=tau, mismatch=mis)
    print(f"{'2-loop SM' if two else '1-loop   '}: v_R {vR:.2e}  M_U {MU:.2e}  1/alpha_U {aUi:.1f}  tau_p ~ {tau:.1e} yr (mismatch {mis:+.3f})", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12785_lr2loop.json"), "w"), indent=1)
