r"""Pass 12896c (step 5) -- two-loop version of the SUSY-scale window (12895d).
Below m_S: two-loop SM gauge + top Yukawa; above m_S: two-loop MSSM gauge + top (tan beta large, y_t matched continuously);
heavy states at one loop: coset vectors as N=1 massive vector multiplets (Delta b = -18 each), three doublet chiral pairs (3/5, 1, 0).
For each m_S solve the link conditions (alpha_Y^-1 = 20 pi SM norm, alpha_2^-1 = 44.71, alpha_3^-1 = 45.31 at mu_*) for (mu_*, M_V, M_H)."""
import json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; aem, s2, as_ = 1 / 127.95, 0.2312, 0.118
aY = aem / (1 - s2); a2 = aem / s2
g0 = np.array([np.sqrt(4 * np.pi * aY * 5 / 3), np.sqrt(4 * np.pi * a2), np.sqrt(4 * np.pi * as_)]); yt0 = np.sqrt(2) * 171.7 / 246.2
SM = dict(b=np.array([41 / 10, -19 / 6, -7.0]), B=np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]), c=np.array([17 / 10, 3 / 2, 2]))
MS = dict(b=np.array([33 / 5, 1.0, -3.0]), B=np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]]), c=np.array([26 / 5, 6, 4]))
dbV = np.full(3, -18.0); dbH = 3 * np.array([3 / 5, 1.0, 0.0])
k = 1 / (16 * np.pi ** 2)
def rhs(t, y, mS, MV, MH):
    g = y[:3]; yt = y[3]; mu = MZ * np.exp(t); th = MS if mu > mS else SM
    bb = th['b'] + (dbH if mu > MH else 0) + (dbV if mu > MV else 0)
    dg = k * g ** 3 * bb + k ** 2 * g ** 3 * (th['B'] @ (g ** 2) - th['c'] * yt ** 2)
    if mu > mS: dy = k * yt * (6 * yt ** 2 - 13 / 15 * g[0] ** 2 - 3 * g[1] ** 2 - 16 / 3 * g[2] ** 2)
    else: dy = k * yt * (4.5 * yt ** 2 - 17 / 20 * g[0] ** 2 - 9 / 4 * g[1] ** 2 - 8 * g[2] ** 2)
    return np.r_[dg, dy]
def couplings(mu, mS, MV, MH):
    sol = solve_ivp(rhs, [0, np.log(mu / MZ)], np.r_[g0, yt0], args=(mS, MV, MH), rtol=1e-9, atol=1e-11, max_step=0.5)
    g = sol.y[:3, -1]; inv = 4 * np.pi / g ** 2
    return np.array([inv[0] * 5 / 3, inv[1], inv[2]])
targets = np.array([20 * np.pi, 44.71, 45.31])
rows = []
for lmS in (8, 9, 10, 10.5, 11, 11.5, 12, 13):
    mS = 10.0 ** lmS; best = None
    for x0 in ([16.9, 0.1, 0.8], [16.5, 0.3, 1.5], [17.0, 0.08, 0.3], [16.2, 0.5, 2.5]):
        f = lambda p: couplings(10 ** p[0], mS, p[1] * 10 ** p[0], 10 ** (p[0] - p[2])) - targets
        ls = least_squares(f, x0, bounds=([14.0, 0.005, 0.0], [18.5, 1.0, 10.0]), diff_step=1e-4)
        if best is None or ls.cost < best.cost: best = ls
    p = best.x; r = np.abs(couplings(10 ** p[0], mS, p[1] * 10 ** p[0], 10 ** (p[0] - p[2])) - targets).max()
    rows.append(dict(log10_mS=lmS, residual=float(r), solved=bool(r < 1e-5), log10_mu=round(float(p[0]), 3), MV_over_mu=round(float(p[1]), 3),
                     log10_MH=round(float(p[0] - p[2]), 2), physical=bool(r < 1e-5 and 10 ** (p[0] - p[2]) > mS)))
res = dict(scan=rows, two_loop_window_start=min((r['log10_mS'] for r in rows if r['physical']), default=None))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12896c_two_loop_susy_scale.json'), 'w'), indent=1)
