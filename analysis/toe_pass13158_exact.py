"""Pass 13158: second variation of ONE block, worked out with 40 digits from the places of its five texts, then rounded and made symmetric.
Why: a flat block (two families almost in one plane) has terms 1/thickness that cancel; ordinary 16-digit numbers lose up to ten digits there, and the canonical rules of the world with them.
switch() puts it in the place of the old formula for single blocks (births, flips, endings).  Tents keep the fast formula, made symmetric."""
from itertools import combinations

import mpmath as mp
import numpy as np
import toe_pass13151_curved as CU
import toe_pass13152_tents as TE

DIGITS = 40
P4 = [tuple(map(int, p)) for p in CU.P4]
TRI = CU.TRI
old = CU.second
places, known = {}, {}
quiet_moves = [False]  # True: births and endings leave the kicks of their thin blocks out from the start (they are taken back afterwards anyway)


def inverse(M):
    n = len(M)
    m = mp.matrix(M) ** -1
    return [[m[i, j] for j in range(n)] for i in range(n)]


def exact(Z):
    """Z: 5 x 5 doubles; the first number of every place is put exactly on the world -t^2 + x^2 = 1"""
    with mp.workdps(DIGITS):
        z = [[mp.mpf(float(v)) for v in r] for r in Z]
        for r in z:
            r[0] = mp.sign(r[0]) * mp.sqrt(max(mp.mpf(0), mp.fsum(v * v for v in r[1:]) - 1))
        G = [[-a[0] * b[0] + mp.fsum(p * q for p, q in zip(a[1:], b[1:])) for b in z] for a in z]
        root = mp.sqrt(abs(mp.det(mp.matrix(G))))
        C = inverse(G)

        def dang(K, a, b, i, j):
            d = lambda p, q: -(K[p][a] * K[b][q] + K[p][b] * K[a][q])
            return d(i, j) - K[i][j] / 2 * (d(i, i) / K[i][i] + d(j, j) / K[j][j])

        H = [[mp.mpf(0)] * 10 for _ in range(10)]
        for t in TRI:
            i, j = [v for v in range(5) if v not in t]
            th = [dang(C, a, b, i, j) for a, b in P4]
            g = inverse([[G[p][q] for q in t] for p in t])
            for m, (a, b) in enumerate(P4):
                if a in t and b in t:
                    a, b = t.index(a), t.index(b)
                    ar = dang(g, a, b, 0, 1) + dang(g, a, b, 0, 2) + dang(g, a, b, 1, 2)
                    for n in range(10):
                        H[m][n] -= ar * th[n] * root
        H = np.array([[float(v) for v in r] for r in H])
    return (H + H.T) / 2


def second(G):
    if quiet_moves[0]:
        return np.zeros((len(G), 10, 10))
    if len(G) == 1:
        k = G.tobytes()
        if k not in known and k in places:
            if len(known) > 4000:
                known.clear()
            known[k] = exact(places[k])
        if k in known:
            return known[k][None].copy()
    H = old(G)
    return (H + H.transpose(0, 2, 1)) / 2


def block(f, Zs):
    Zs = np.array(Zs)
    G = ((Zs * CU.ETA) @ Zs.T)[None]
    assert np.linalg.det(G[0]) < 0
    if len(places) > 20000:
        places.clear()
    places[G.tobytes()] = Zs
    return G


def switch(on=True):
    CU.second = TE.second = second if on else old
