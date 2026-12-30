"""Pass 13140: helper.  Families (tetrahedra) of a crystal pattern, written once per cell: (place, cell offset) x 4."""
import numpy as np
from scipy.spatial import Delaunay

A15 = np.array([(0, 0, 0), (2, 2, 2), (1, 2, 0), (3, 2, 0), (0, 1, 2), (0, 3, 2), (2, 0, 1), (2, 0, 3)]) / 4
Z = np.array([(0.5, 0, 0.5), (0, 0.5, 0.5), (0.5, 0.5, 0.5), (1 / 3, 2 / 3, 0), (2 / 3, 1 / 3, 0), (0, 0, 0.25), (0, 0, 0.75)])
HEX = np.array([(1, 0, 0), (-0.5, 3**0.5 / 2, 0), (0, 0, 0.993)])
PAT = {"A15": (A15, np.eye(3)), "Z": (Z, HEX)}


def cell(name):
    f, A = PAT[name]
    n, k = 7, len(f)
    G = np.array(list(np.ndindex(n, n, n)))
    P = (f[None] + G[:, None]).reshape(-1, 3) @ A
    T = Delaunay(P + np.random.default_rng(0).normal(0, 1e-7, P.shape)).simplices
    out = set()
    for t in np.sort(T, 1):
        g = G[t // k]
        o = g[np.lexsort((t % k, g[:, 2], g[:, 1], g[:, 0]))[0]]
        if (np.abs(g - 3).max() <= 2) and (o == 3).all():
            out.add(tuple(sorted((*(int(y) for y in g[i] - 3), int(t[i] % k)) for i in range(4))))
    return sorted(out), f, A


def torus(name, n):
    """families on an n^3 torus as vertex numbers; fractional positions"""
    C, f, A = cell(name)
    k = len(f)
    num = lambda g, p: (((g[0] % n) * n + g[1] % n) * n + g[2] % n) * k + p
    T = [tuple(sorted(num((a + x, b + y, c + z), p) for a, b, c, p in t)) for t in C for x in range(n) for y in range(n) for z in range(n)]
    P = np.array([f[p] + g for g in np.ndindex(n, n, n) for p in range(k)])
    return T, P, A
