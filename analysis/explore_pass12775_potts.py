r"""Pass 12775 (2): the vertex-lattice quantum 3-state Potts (Z3 clock) model of Pass 12774 on larger tori, memory-lean.
Twisted-sector ground energies by Lanczos with diagonals built from digit arithmetic (no full digit table), sizes 2x4, 2x5, 2x6 (V = 8-12) and
3x5 (V = 15, 1.4e7 states).  For each: g*/J (r = 1/2 of the twist gap) and the steepness |dr/d(g/J)| at g* (central difference +-0.05),
whose growth with V separates a first-order (~V) from a continuous transition.  Combined with Pass 12774 (2x2, 2x3, 3x3, 3x4).
usage: py -3 analysis/explore_pass12775_potts.py"""
import json, math, os, time
import numpy as np
from scipy.sparse.linalg import eigsh, LinearOperator
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SECT = ((0, 0), (1, 0), (0, 1), (1, 1), (1, 2))


def edges(Lx, Ly):
    vid = lambda i, j: (i % Lx) * Ly + (j % Ly)
    return [(vid(i, j), vid(i + di, j + dj), 1 if i + di >= Lx else 0, 1 if j + dj >= Ly else 0)
            for i in range(Lx) for j in range(Ly) for (di, dj) in ((1, 0), (0, 1), (1, 1))]


def diags(Lx, Ly):
    V = Lx * Ly; E = edges(Lx, Ly); dim = 3 ** V
    idx = np.arange(dim, dtype=np.int64)
    dig = lambda a: ((idx // 3 ** (V - 1 - a)) % 3).astype(np.int8)
    cosv = np.cos(2 * np.pi * np.arange(3) / 3)
    out = {q: np.zeros(dim) for q in SECT}
    cache = {}
    for (u, w, s1, s2) in E:
        du = cache.setdefault(u, dig(u)); dw = cache.setdefault(w, dig(w))
        base = (dw.astype(np.int16) - du) % 3
        for q in SECT:
            out[q] += cosv[(base + q[0] * s1 + q[1] * s2) % 3]
    return V, out


def e0(V, diag, J, g):
    dg = -2 * J * diag; dim = len(dg)
    def mv(x):
        X = x.reshape([3] * V); acc = np.zeros_like(X)
        for a in range(V):
            acc += np.roll(X, 1, axis=a) + np.roll(X, -1, axis=a)
        return dg * x - g * acc.reshape(-1)
    return float(eigsh(LinearOperator((dim, dim), matvec=mv, dtype=float), k=1, which="SA", tol=1e-9, ncv=12, maxiter=20000,
                       return_eigenvectors=False)[0])


out = {}
for (Lx, Ly) in ((2, 4), (2, 5), (2, 6), (3, 5)):
    t0 = time.time(); V, D = diags(Lx, Ly); J = 1.0
    cl = min(float(-2 * (D[q].max() - D[(0, 0)].max())) for q in SECT[1:]) * -1
    cl = min(float(2 * D[(0, 0)].max() - 2 * D[q].max()) for q in SECT[1:])
    cache = {}
    def r_of(x):
        if x not in cache:
            E00 = e0(V, D[(0, 0)], J, x); Et = min(e0(V, D[q], J, x) for q in SECT[1:])
            cache[x] = (Et - E00) / cl
        return cache[x]
    grid = [2.2, 2.6, 3.0] if V >= 15 else [1.5, 2.0, 2.5, 3.0, 3.5]
    rs = [r_of(x) for x in grid]
    gstar = None
    for a, b, ra, rb in zip(grid, grid[1:], rs, rs[1:]):
        if (ra - 0.5) * (rb - 0.5) <= 0:
            gstar = brentq(lambda x: r_of(x) - 0.5, a, b, xtol=2e-3 if V >= 15 else 1e-4); break
    slope = abs(r_of(gstar + 0.05) - r_of(gstar - 0.05)) / 0.1 if gstar else None
    out[f"{Lx}x{Ly}"] = dict(V=V, classical_twist_cost_over_J=cl, grid=grid, r=rs, gstar_over_J=gstar, steepness=slope)
    print(f"{Lx}x{Ly} (V={V}): twist cost {cl:.1f} J; g*/J = {gstar}; steepness |dr/dg| = {slope}  ({time.time()-t0:.0f}s)", flush=True)
    del D
P74 = json.load(open(os.path.join(ROOT, "data", "explore_pass12774_potts.json")))
out["pass12774"] = {k: dict(V=v["V"], gstar_over_J=v["gstar_over_J"]) for k, v in P74.items()}
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12775_potts.json"), "w"), indent=1)
