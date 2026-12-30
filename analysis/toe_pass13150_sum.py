"""Pass 13150a: is the entanglement of all small balls together Einstein's action?  In a curved space a ball of fixed volume (radius r if flat) has surface
4 pi r^2 (1 - R r^2/30), R = curvature.  Entropy = eta x cut pairs (13149).  Then sum over places, weighted with clocks N, of the balls' entropy = const -
c sum N R: its rest under change of shape is the static law of angles.  Test of the only step that is about lists: a bumpy world, metric psi^4, texts
thrown with one text per volume and evened, partners by touching.  Cut pairs of balls of n texts against the exact R = -8 lap psi / psi^5.
usage: sum.py SEED AMP"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.spatial import Delaunay, cKDTree

if __name__ == "__main__":
    seed, amp = int(sys.argv[1]), float(sys.argv[2])
    rng = np.random.default_rng(seed)
    q = 2 * np.pi
    ps = lambda x: 1 + amp * np.cos(q * x).sum(-1) / 3
    cur = lambda x: 8 * q * q * amp * np.cos(q * x).sum(-1) / 3 / ps(x) ** 5
    M = 16000
    X = np.zeros((0, 3))
    while len(X) < M:
        y = rng.random((M, 3))
        X = np.concatenate([X, y[rng.random(M) < (ps(y) / (1 + amp)) ** 6]])
    X = X[:M]
    vol = np.mean(ps(rng.random((400000, 3))) ** 6)
    s = (vol / M) ** (1 / 3)  # true length unit: one text per volume
    G = np.array(list(np.ndindex(3, 3, 3))) - 1

    def wrap(X):
        P = (X[None] + G[:, None]).reshape(-1, 3)
        i = np.tile(np.arange(M), 27)
        k = ((P > -0.12) & (P < 1.12)).all(1)
        o = np.argsort(~(np.where(k)[0] // M == 13), kind="stable")
        k = np.where(k)[0][o]
        return P[k], i[k]

    def partners(X):
        P, i = wrap(X)
        T = Delaunay(P).simplices
        T = T[(T < M).any(1)]
        e = np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)])
        return P, i, e[(e < M).any(1)]

    for _ in range(5):  # evening: a step to the middle of the partners, weighted with the wanted density
        P, i, e = partners(X)
        e = np.unique(np.sort(np.concatenate([e, e[:, ::-1]])[:, :2], 1), axis=0)
        w = ps((P[e[:, 0]] + P[e[:, 1]]) / 2) ** 6
        S, W = np.zeros((len(P), 3)), np.zeros(len(P))
        for a, b in ((0, 1), (1, 0)):
            np.add.at(S, e[:, a], w[:, None] * P[e[:, b]])
            np.add.at(W, e[:, a], w)
        X = (X + 0.5 * (S[:M] / W[:M, None] - X)) % 1
    P, i, e = partners(X)
    d = np.round(P[e[:, 1]] - X[i[e[:, 1]]] - (P[e[:, 0]] - X[i[e[:, 0]]])).astype(int)
    f = np.unique(np.concatenate([np.c_[i[e], d], np.c_[i[e[:, ::-1]], -d]]), axis=0)
    f = f[(f[:, 0] < f[:, 1])]
    a, b = f[:, 0], f[:, 1]
    cen = rng.random((2500, 3))
    tree = cKDTree(X, boxsize=1)
    out = dict(seed=seed, amp=amp, texts=M, partners=2 * len(a) / M, R_range=[float(cur(X).min() * s * s), float(cur(X).max() * s * s)], rows=[])
    sizes = [60, 120, 240, 480, 900]
    cut = np.zeros((len(cen), len(sizes)))
    Rb = np.zeros_like(cut)
    pa = np.argsort(np.r_[a, b], kind="stable")
    nb = np.r_[b, a][pa]
    st = np.r_[0, np.cumsum(np.bincount(np.r_[a, b], minlength=M))]
    for c, x in enumerate(cen):
        k = tree.query(x, 1500)[1]
        y = X[k] - x
        y -= np.round(y)
        D = np.linalg.norm(y, axis=1) * (ps(x) ** 2 + 4 * ps(x + y / 2) ** 2 + ps(x + y) ** 2) / 6
        o = k[np.argsort(D)]
        for z, n in enumerate(sizes):
            B = np.zeros(M, bool)
            B[o[:n]] = True
            cut[c, z] = sum((~B[nb[st[t] : st[t + 1]]]).sum() for t in o[:n])
            Rb[c, z] = cur(X[o[:n]]).mean() * s * s
    for z, n in enumerate(sizes):
        r = (3 * n / 4 / np.pi) ** (1 / 3)
        A = np.stack([np.ones(len(cen)), Rb[:, z] * r * r / 30], 1)
        c, *_ = np.linalg.lstsq(A, cut[:, z], rcond=None)
        g = np.random.default_rng(0)
        bs = [np.linalg.lstsq(A[u], cut[u, z], rcond=None)[0] for u in g.integers(0, len(cen), (200, len(cen)))]
        sl = [-v[1] / v[0] for v in bs]
        out["rows"].append(dict(texts=n, cut=float(c[0]), per_surface=float(c[0] / 4 / np.pi / r**2), slope=float(-c[1] / c[0]), error=float(np.std(sl))))
        print(out["rows"][-1], flush=True)
    deg = np.bincount(np.r_[a, b], minlength=M)
    z = np.polyfit(cur(X) * s * s, deg, 1)
    out["partners_per_R"] = float(z[0] / z[1])
    # is the density as wanted?  share of texts where R > 0 and R < 0 against volume
    u = rng.random((400000, 3))
    out["density_ratio"] = float((cur(X) > 0).mean() / (ps(u) ** 6 * (cur(u) > 0)).mean() * (ps(u) ** 6).mean())
    print(out["partners_per_R"], out["density_ratio"])
    print(out["partners"], out["R_range"])
    json.dump(out, open(f"../data/toe_pass13150_sum_{seed}_{amp}.json", "w"), indent=1)
