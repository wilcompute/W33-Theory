"""Pass 13178 A: gravity from counting trees WITHOUT labels.  Exchange between two points = chance that a random walk of duration t leads from one to the other (only distances matter, no grid, no labels).
 weighted trees of the whole space ~ det(1 - W), W = e^(t Laplace).   log det = - sum_n Tr W^n / n = - V/(16 pi^2 t^2) [ zeta(3) + zeta(2) t R/6 + ... ]   in 4 dimensions: volume term + Einstein's term, nothing else at this order.
 check with exact vibration spectra of closed spaces of different shape: is the curvature part -R V/(576 t) for all with ONE number?"""
import json
import numpy as np
from scipy.special import zeta
def S(d, r=1.):                                         # sphere: eigenvalues, multiplicities
    l = np.arange(0, 400); E = l * (l + d - 1) / r ** 2; m = {1: np.where(l == 0, 1, 2), 2: 2 * l + 1, 3: (l + 1) ** 2, 4: (2 * l + 3) * (l + 1) * (l + 2) / 6}[d]; return E, m.astype(float)
def CP2(): k = np.arange(0, 300); return 4. * k * (k + 2), (k + 1.) ** 3
def heat(parts, t): return np.prod([(m * np.exp(-t * E)).sum() for E, m in parts])
pi = np.pi; SP = {"flat": ([S(1)] * 4, (2 * pi) ** 4, 0.), "S4": ([S(4)], 8 * pi ** 2 / 3, 12.), "S2xS2": ([S(2), S(2)], 16 * pi ** 2, 4.), "S3xS1": ([S(3), S(1)], 4 * pi ** 3, 6.), "S2xS1xS1": ([S(2), S(1), S(1)], 16 * pi ** 3, 2.), "S2xS2 unequal": ([S(2), S(2, 2.)], 64 * pi ** 2, 2.5), "CP2": ([CP2()], pi ** 2 / 2, 24.)}
out = []
for nm, (P, V, R) in SP.items():
    for t in (.04, .02, .01):
        n = np.arange(1, 4000); v = np.array([heat(P, t * x) for x in n if t * x < 60] ); n = n[:len(v)]; L = -((v - 1) / n).sum()       # silent mode (constant) taken out; the sum over its part is the usual log
        L -= (1 / n).sum() - 0.; L0 = -V / (16 * pi ** 2 * t * t) * zeta(3); out.append(dict(space=nm, t=t, R=R, measured=float((L - L0) * 576 * t / V), predicted=-R))
for nm in SP: q = [o["measured"] for o in out if o["space"] == nm]; print(nm, "R", SP[nm][2], "measured curvature part at t=.04,.02,.01:", np.round(q, 3), " limit", round(2 * q[2] - q[1], 3))
G = dict(one_over_16piG_times_t=1 / 1152, newton_over_t=float(72 / pi), walk_time_in_planck_area=float(pi / 72), vacuum_term=float(-18 * zeta(3) / pi ** 2)); print(G)
json.dump(dict(rows=out, constants=G), open("../data/toe_pass13178_walk.json", "w"), indent=1)
