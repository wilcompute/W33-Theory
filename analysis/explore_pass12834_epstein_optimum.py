r"""Pass 12834b -- global minimum of the fermion Casimir energy over all flat 3-tori of fixed volume.
Bulk-subtracted energy (pass 12833 / parallel) is proportional to the Epstein sum over the period lattice,
   Z_L = sum_{v in L, v != 0} |v|^{-4}   at unit covolume (the -34/pi^2 prefactor makes lower Z_L lower energy? no:
energy density = +34/pi^2 * Z_L for the fermion-dominated content, so the minimum of Z_L is preferred).
Compute Z for SC, BCC, FCC and minimise over all lattices (6 Gram parameters, covolume fixed) from random starts.
Sum to radius R with the uniform-density tail 4 pi / R (identical for all unit-covolume lattices).
"""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
from scipy.special import erfc
R = None
def _vecs(Bm, rmax):
    inv = np.linalg.inv(Bm)
    nmax = np.ceil(rmax * np.linalg.norm(inv, axis=1)).astype(int)
    g = [np.arange(-m, m + 1) for m in nmax]
    N = np.stack(np.meshgrid(*g, indexing="ij"), -1).reshape(-1, 3)
    V = N @ Bm.T; r2 = np.einsum("ij,ij->i", V, V)
    return r2[(r2 > 1e-12) & (r2 < rmax * rmax)]
def Z(Bm):
    """exact Ewald / theta representation of sum' |v|^-4 at unit covolume (s = 2)"""
    Bm = Bm / abs(np.linalg.det(Bm)) ** (1 / 3)
    Bd = np.linalg.inv(Bm).T
    x = np.pi * _vecs(Bm, 4.0); xw = np.pi * _vecs(Bd, 4.0)
    S1 = np.sum((1 + x) * np.exp(-x) / x ** 2)
    G = 2 * xw ** -0.5 * np.exp(-xw) - 2 * np.sqrt(np.pi) * erfc(np.sqrt(xw))      # Gamma(-1/2, x)
    S2 = np.sum(xw ** 0.5 * G)
    return float(np.pi ** 2 * (1.5 + S1 + S2))
SC = np.eye(3)
FCC = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]], float).T
BCC = np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]], float).T
res = dict(method='exact Ewald theta', Z_SC=Z(SC), Z_BCC=Z(BCC), Z_FCC=Z(FCC))
def param(x):
    L = np.array([[np.exp(x[0]), 0, 0], [x[3], np.exp(x[1]), 0], [x[4], x[5], np.exp(x[2])]])
    return L.T
rng = np.random.default_rng(1); best = None
for _ in range(40):
    x0 = rng.normal(scale=0.3, size=6)
    r = minimize(lambda x: Z(param(x)), x0, method="Nelder-Mead", options=dict(maxiter=3000, xatol=1e-6, fatol=1e-9))
    if best is None or r.fun < best.fun: best = r
Bopt = param(best.x); Bopt /= abs(np.linalg.det(Bopt)) ** (1 / 3)
G = Bopt.T @ Bopt
# compare Gram invariants with FCC: ratios of the shortest-vector shell
V = np.array([Bopt @ np.array(n) for n in itertools.product(range(-3, 4), repeat=3) if any(n)])
l2 = np.sort(np.einsum("ij,ij->i", V, V))
res["Z_optimum"] = float(best.fun)
res["optimum_shortest_shell_count"] = int(np.sum(l2 < l2[0] * (1 + 1e-3)))
res["FCC_kissing_number"] = 12
res["optimum_is_FCC"] = bool(abs(best.fun - res["Z_FCC"]) < 1e-4 and res["optimum_shortest_shell_count"] == 12)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12834_epstein_optimum.json"), "w"), indent=1)
