r"""Pass 12806 (2): self-consistent solve of (mu_*, M_V, M_H) with hypercharge thresholds included.
Two-loop SM running gives 1/alpha_i^SM(mu).  Heavy states below mu modify the couplings at mu (one loop):
    1/alpha_i(mu) = 1/alpha_i^SM(mu) - sum_H (Delta b_i^H / 2 pi) ln(mu / M_H)   (for M_H < mu)
Targets at mu: 1/alpha_Y = 62.832 (W33 U(1) link, q0 = 1/2), 1/alpha_2 = 44.706 (rank-27 SO(5) link), 1/alpha_3 = 45.31 (rank-26 colour link).
Heavy states: V = E6/SU(3)^3 coset vectors (3,3,3)+c.c.: Delta b_2 = Delta b_3 = -31.5, Delta b_Y = (5/3) r Delta b_2 with r = Delta b_1/Delta b_2 scanned
(r = 1 for complete SU(5)-like multiplets); H = three generations of H+Hbar Dirac doublets (Y = +-1/2): Delta b_2 = 2, Delta b_Y = 2, Delta b_3 = 0.
usage: py -3 analysis/explore_pass12806_selfconsistent_thresholds.py"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; a_em = 1 / 127.951; s2 = 0.23122; a_s0 = 0.1180; yt0 = 0.99
a1 = 5 / 3 * a_em / (1 - s2); a2 = a_em / s2
b = np.array([41 / 10, -19 / 6, -7.0]); B = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12.0], [11 / 10, 9 / 2, -26.0]]); dY = np.array([17 / 10, 3 / 2, 2.0])
def rhs(t, y):
    a = y[:3]; yt = y[3]; g1s, g2s, g3s = 4 * np.pi * a
    da = b / (2 * np.pi) * a ** 2 + a ** 2 / (8 * np.pi ** 2) * (B @ a) - dY * a ** 2 * yt ** 2 / (32 * np.pi ** 3)
    return np.concatenate([da, [yt / (16 * np.pi ** 2) * (4.5 * yt ** 2 - 8 * g3s - 2.25 * g2s - 0.85 * g1s)]])
sol = solve_ivp(rhs, [0, np.log(1.22e19 / MZ)], [a1, a2, a_s0, yt0], rtol=1e-10, atol=1e-13, dense_output=True)
def sm(t): a = sol.sol(t); return np.array([5 / 3 / a[0], 1 / a[1], 1 / a[2]])        # (1/aY, 1/a2, 1/a3)
target = np.array([2 * np.pi * 40 / 4, np.pi / 2 * np.sqrt(810), 4 * np.pi / (4 * np.sqrt(3 / (0.75 * 26 ** 2 + 4.5 * 26)))])
rows = []
for r in (0.0, 0.5, 1.0, 1.5):
    dbV = np.array([5 / 3 * r * -31.5, -31.5, -31.5]); dbH = np.array([2.0, 2.0, 0.0])
    def F(x):
        t, LV, LH = x                                   # t = ln(mu/MZ), LV = ln(mu/M_V) >= 0, LH = ln(mu/M_H) >= 0
        return sm(t) - dbV / (2 * np.pi) * max(LV, 0) - dbH / (2 * np.pi) * max(LH, 0) - target
    x0 = np.array([np.log(1e16 / MZ), 0.07, 3.9]); x = fsolve(F, x0, full_output=True)
    t, LV, LH = x[0]; res = np.abs(F(x[0])).max()
    rows.append(dict(r=r, log10_mu_star=float(np.log10(MZ * np.exp(t))), MV_over_mu=float(np.exp(-LV)), mu_over_MH=float(np.exp(LH)), residual=float(res)))
    print("r = %.1f: mu_* = 10^%.3f GeV, M_V = %.3f mu_*, M_H = mu_*/%.1f  (residual %.1e)" % (r, rows[-1]["log10_mu_star"], rows[-1]["MV_over_mu"], rows[-1]["mu_over_MH"], res))
json.dump(dict(targets=target.tolist(), rows=rows), open(os.path.join(ROOT, "data", "explore_pass12806_selfconsistent_thresholds.json"), "w"), indent=1)
