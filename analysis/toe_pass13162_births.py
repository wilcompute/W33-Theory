"""Pass 13162f: the same living worlds as 13160 (births on level fronts, masses checked, asked early), with the innermost geometry routine compiled.
usage: births.py N0 SEED TMAX LIMIT    (env LAG SLOPE MASS as in 13160_level)"""
import os
import sys

import numpy as np
from numba import njit

import toe_pass13151_curved as CU

TRI = np.array(CU.TRI)
REST = np.array([[v for v in range(5) if v not in t] for t in CU.TRI])
P4 = np.array(CU.P4)


@njit(cache=True)
def angle(C, a, b, i, j):
    f = lambda p, q: -(C[p, a] * C[b, q] + C[p, b] * C[a, q])
    return f(i, j) - C[i, j] / 2 * (f(i, i) / C[i, i] + f(j, j) / C[j, j])


@njit(cache=True)
def second(G):
    H = np.zeros((len(G), 10, 10))
    for n in range(len(G)):
        C = np.linalg.inv(G[n])
        root = np.sqrt(abs(np.linalg.det(G[n])))
        th, g = np.zeros(10), np.zeros((3, 3))
        for z in range(10):
            t = TRI[z]
            for k in range(10):
                th[k] = angle(C, P4[k, 0], P4[k, 1], REST[z, 0], REST[z, 1])
            for x in range(3):
                for y in range(3):
                    g[x, y] = G[n, t[x], t[y]]
            c = np.linalg.inv(g)
            for m in range(10):
                a = b = -1
                for x in range(3):
                    if t[x] == P4[m, 0]:
                        a = x
                    if t[x] == P4[m, 1]:
                        b = x
                if a >= 0 and b >= 0:
                    ar = angle(c, a, b, 0, 1) + angle(c, a, b, 0, 2) + angle(c, a, b, 1, 2)
                    for k in range(10):
                        H[n, m, k] -= ar * th[k] * root
    return H


slow = CU.second
CU.second = second

if __name__ == "__main__":
    import time

    rng = np.random.default_rng(0)
    A = rng.normal(size=(200, 5, 5))
    G = (A * CU.ETA) @ A.transpose(0, 2, 1)
    second(G[:1])
    t0 = time.time()
    x = slow(G)
    t1 = time.time()
    y = second(G)
    print("same numbers:", float((abs(x - y).max((1, 2)) / abs(x).max((1, 2))).max()), "faster:", round((t1 - t0) / (time.time() - t1 + 1e-9)), flush=True)
    import toe_pass13160_level as M

    M.L.PASS = "13162"
    M.L.top = M.top
    M.L.small(int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(os.environ.get("LAG", 0.1)))
