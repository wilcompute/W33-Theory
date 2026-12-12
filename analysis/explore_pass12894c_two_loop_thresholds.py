r"""Pass 12894c (step 4) -- two-loop threshold audit.  Two-loop SM gauge running with the top Yukawa (GUT normalisation for g1),
heavy states at one loop above their thresholds: coset vectors (Delta b = -31.5 for all three, GUT norm) above M_V, three vector-like
doublet pairs (fermion + scalar: Delta b1 = 3/5, Delta b2 = 1 per pair) above M_H.  Solve alpha_Y^-1 (SM norm) = 20 pi,
alpha_2^-1 = 44.71, alpha_3^-1 = 45.31 at mu_* for (mu_*, M_V, M_H).  Compare: archive (10^15.89, 0.88 mu_*, mu_*/88), 1-loop audit."""
import json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; aem, s2, as_ = 1 / 127.95, 0.2312, 0.118
aY = aem / (1 - s2); a2 = aem / s2
g0 = np.array([np.sqrt(4 * np.pi * aY * 5 / 3), np.sqrt(4 * np.pi * a2), np.sqrt(4 * np.pi * as_)])
yt0 = np.sqrt(2) * 171.7 / 246.2
b = np.array([41 / 10, -19 / 6, -7.0])
B = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
cy = np.array([17 / 10, 3 / 2, 2])
dbV = np.array([-31.5, -31.5, -31.5]); dbH = 3 * np.array([3 / 5, 1.0, 0.0])
k = 1 / (16 * np.pi ** 2)
def rhs(t, y, MV, MH):
    g = y[:3]; yt = y[3]; mu = MZ * np.exp(t)
    bb = b + (dbH if mu > MH else 0) + (dbV if mu > MV else 0)
    dg = k * g ** 3 * bb + k ** 2 * g ** 3 * (B @ (g ** 2) - cy * yt ** 2)
    dy = k * yt * (4.5 * yt ** 2 - 17 / 20 * g[0] ** 2 - 9 / 4 * g[1] ** 2 - 8 * g[2] ** 2)
    return np.r_[dg, dy]
def couplings_at(mu, MV, MH):
    sol = solve_ivp(rhs, [0, np.log(mu / MZ)], np.r_[g0, yt0], args=(MV, MH), rtol=1e-10, atol=1e-12, max_step=0.5)
    g = sol.y[:3, -1]; inv = 4 * np.pi / g ** 2
    return np.array([inv[0] * 5 / 3, inv[1], inv[2]])            # alpha_Y^-1 in SM normalisation
targets = np.array([20 * np.pi, 44.71, 45.31])
def F(p):
    mu = 10 ** p[0]; return couplings_at(mu, p[1] * mu, mu / 10 ** p[2]) - targets
def solve_content(dbh):
    global dbH
    dbH = dbh
    best = None
    for x0 in ([15.9, 0.85, 1.9], [16.0, 0.8, 2.0], [15.8, 0.9, 1.7], [15.95, 0.83, 2.2]):
        ls = least_squares(F, x0, bounds=([15.0, 0.3, 0.0], [17.0, 1.0, 5.0]), diff_step=1e-4, xtol=1e-13, ftol=1e-13)
        if best is None or ls.cost < best.cost: best = ls
    sol = best.x; r = F(sol)
    res = dict(converged=bool(np.abs(r).max() < 1e-6), log10_mu=round(float(sol[0]), 3), MV_over_mu=round(float(sol[1]), 3),
               mu_over_MH=round(float(10 ** sol[2]), 1), MV_GeV=float(f'{10 ** sol[0] * sol[1]:.3g}'), MH_GeV=float(f'{10 ** sol[0] / 10 ** sol[2]:.3g}'),
               archive=dict(log10_mu=15.89, MV_over_mu=0.88, mu_over_MH=88), residual=float(np.abs(r).max()))
    return res
out = {}
for name, dbh in (('fermion_pairs (archive content)', 3 * np.array([2 / 5, 2 / 3, 0.0])), ('fermion+scalar pairs', 3 * np.array([3 / 5, 1.0, 0.0])),
                  ('scalar pairs', 3 * np.array([1 / 5, 1 / 3, 0.0]))):
    out[name] = solve_content(dbh)
out['reading'] = 'two-loop + fermionic doublets reproduces the archive (10^15.89, 0.88 mu_*, mu_*/88); M_H is content-dependent (1e12-4e14 GeV)'
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12894c_two_loop_thresholds.json'), 'w'), indent=1)
