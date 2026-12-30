"""Pass 13151d: where do the missing 10 to 20 per cent of 13150 (L758) come from?  Same bumpy worlds, three ways to place texts:
  thrown   no evening at all: number of texts per true volume exact on average
  evened   as in 13150: weight psi^6 in each step.  Such steps do not rest at density psi^6 but near psi^(6 x 3/5) (known for centre-of-cell steps)
  righted  evening with weight (psi^6)^(5/3), whose rest density is psi^6
Correction for wrong density measured on the spot too: a second fit with the local count of texts per volume.
usage: missing.py WAY SEED AMP"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.spatial import Delaunay, cKDTree

if __name__ == "__main__":
    way, seed, amp = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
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
    s = (vol / M) ** (1 / 3)
    G = np.array(list(np.ndindex(3, 3, 3))) - 1

    def partners(X):
        P = (X[None] + G[:, None]).reshape(-1, 3)
        i = np.tile(np.arange(M), 27)
        k = ((P > -0.12) & (P < 1.12)).all(1)
        k = np.where(k)[0][np.argsort(~(np.where(k)[0] // M == 13), kind="stable")]
        P, i = P[k], i[k]
        T = Delaunay(P).simplices
        T = T[(T < M).any(1)]
        e = np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)])
        return P, i, e[(e < M).any(1)]

    pw = {"thrown": 6, "evened": 6, "righted": 10}[way]
    for _ in range(0 if way == "thrown" else 5):
        P, i, e = partners(X)
        e = np.unique(np.sort(e, 1), axis=0)
        w = ps((P[e[:, 0]] + P[e[:, 1]]) / 2) ** pw
        S, W = np.zeros((len(P), 3)), np.zeros(len(P))
        for a, b in ((0, 1), (1, 0)):
            np.add.at(S, e[:, a], w[:, None] * P[e[:, b]])
            np.add.at(W, e[:, a], w)
        X = (X + 0.5 * (S[:M] / W[:M, None] - X)) % 1
    P, i, e = partners(X)
    d = np.round(P[e[:, 1]] - X[i[e[:, 1]]] - (P[e[:, 0]] - X[i[e[:, 0]]])).astype(int)
    f = np.unique(np.concatenate([np.c_[i[e], d], np.c_[i[e[:, ::-1]], -d]]), axis=0)
    f = f[f[:, 0] < f[:, 1]]
    a, b = f[:, 0], f[:, 1]
    C = 4000
    cen = rng.random((C, 3))
    tree = cKDTree(X, boxsize=1)
    sizes = [60, 120, 240, 480, 900]
    cut, Rb = np.zeros((C, 5)), np.zeros((C, 5))
    pa = np.argsort(np.r_[a, b], kind="stable")
    nb = np.r_[b, a][pa]
    st = np.r_[0, np.cumsum(np.bincount(np.r_[a, b], minlength=M))]
    ln = np.diff(st)
    rank = np.full(M, 10**9)
    for c, x in enumerate(cen):
        k = tree.query(x, 1500)[1]
        y = X[k] - x
        y -= np.round(y)
        D = np.linalg.norm(y, axis=1) * (ps(x) ** 2 + 4 * ps(x + y / 2) ** 2 + ps(x + y) ** 2) / 6
        o = k[np.argsort(D)][:900]
        rank[o] = np.arange(900)
        idx = np.repeat(st[o] - np.r_[0, np.cumsum(ln[o])[:-1]], ln[o]) + np.arange(ln[o].sum())
        ra, rb = np.repeat(np.arange(900), ln[o]), rank[nb[idx]]
        cr = cur(X[o]) * s * s
        for z, n in enumerate(sizes):
            cut[c, z] = ((ra < n) & (rb >= n)).sum()
            Rb[c, z] = cr[:n].mean()
        rank[o] = 10**9
    out = dict(way=way, seed=seed, amp=amp, texts=M, partners=2 * len(a) / M, rows=[])
    for z, n in enumerate(sizes):
        r = (3 * n / 4 / np.pi) ** (1 / 3)
        A = np.stack([np.ones(C), Rb[:, z] * r * r / 30], 1)
        c = np.linalg.lstsq(A, cut[:, z], rcond=None)[0]
        out["rows"].append(dict(texts=n, per_surface=float(c[0] / 4 / np.pi / r**2), slope=float(-c[1] / c[0])))
    z = np.polyfit(cur(X) * s * s, ln, 1)
    out["partners_per_R"] = float(z[0] / z[1])
    # density: texts per true volume as straight line in R
    u = rng.random((1600000, 3))
    R, v = cur(u) * s * s, ps(u) ** 6
    h = np.linspace(R.min(), R.max(), 13)
    V = np.histogram(R, h, weights=v)[0] / v.sum() * M
    n = np.histogram(cur(X) * s * s, h)[0]
    m = np.histogram(R, h, weights=v * R)[0] / v.sum() * M / V
    A = np.stack([np.ones(12), m], 1) * np.sqrt(V)[:, None]
    c = np.linalg.lstsq(A, n / np.sqrt(V), rcond=None)[0]
    out["density_per_R"] = float(c[1] / c[0])
    print(way, seed, [round(q["slope"], 3) for q in out["rows"]], [round(q["per_surface"], 3) for q in out["rows"]], "partners/R", round(out["partners_per_R"], 4), "density/R", round(out["density_per_R"], 4), flush=True)
    json.dump(out, open(f"../data/toe_pass13151_missing_{way}_{seed}_{amp}.json", "w"), indent=1)
