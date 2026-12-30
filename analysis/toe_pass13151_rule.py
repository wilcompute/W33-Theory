"""Pass 13151a: a local rule that brings a list to rest.  Families are CURVED (pieces of a unit sphere), so S = sum l gap + 2 V has dS/dl = gap exactly
(Schlaefli) and every list thrown on the round world is at rest.  S is a saddle.  Rule with two speeds, both local:
  slow: every pair changes by  dl = a gap                      (shape, up in S = less entanglement)
  fast: partners swap size:  s_i -> s_i - k (g_i - g_j), g_i = sum over pairs of i of (l/2) gap, all pairs of i change by dl = l ds/2   (down in S)
If S'' = H is positive on size swaps and has no further positive direction (counted here), then for k large all motions die out (fast part: P'HP > 0;
slow part: Schur complement < 0), so the rule ends at rest, up to pushes, which change nothing.
usage: rule.py N SEED AMP"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.spatial import ConvexHull

P3 = np.array(list(combinations(range(4), 2)))
OPP = [5, 4, 3, 2, 1, 0]


class World:
    def __init__(w, T, N):
        w.T, w.N = np.sort(T, 1), N
        e = np.concatenate([w.T[:, p] for p in P3])
        w.E, k = np.unique(e, axis=0, return_inverse=True)
        w.id = k.reshape(6, -1).T
        w.m = len(w.E)

    def angles(w, l):
        c = np.cos(l[w.id])
        G = np.ones((len(c), 4, 4), c.dtype)
        for k, (a, b) in enumerate(P3):
            G[:, a, b] = G[:, b, a] = c[:, k]
        C = np.linalg.inv(G)
        i, j = P3[OPP].T
        return np.arccos(-C[:, i, j] / np.sqrt(C[:, i, i] * C[:, j, j])), (np.linalg.det(G).real > 0) & (C[:, range(4), range(4)].real > 0).all(1)

    def gap(w, l):
        th, ok = w.angles(l)
        return (2 * np.pi - np.bincount(w.id.ravel(), th.ravel(), w.m)) if ok.all() else np.full(w.m, np.nan)

    def second(w, l):
        H = np.zeros((w.m, w.m))
        for k in range(6):
            q = l.astype(complex)[w.id]
            c = np.cos(q + 1e-30j * (np.arange(6) == k))
            G = np.ones((len(c), 4, 4), complex)
            for z, (a, b) in enumerate(P3):
                G[:, a, b] = G[:, b, a] = c[:, z]
            C = np.linalg.inv(G)
            i, j = P3[OPP].T
            d = np.arccos(-C[:, i, j] / np.sqrt(C[:, i, i] * C[:, j, j])).imag / 1e-30
            np.add.at(H, (w.id, w.id[:, [k] * 6]), -d)
        return H


def sphere(N, seed):
    if N == 120:
        from toe_pass13150_round import cell600

        X = cell600()
        X = X / np.linalg.norm(X, axis=1)[:, None]
    else:
        X = np.random.default_rng(seed).normal(size=(N, 4))
        X /= np.linalg.norm(X, axis=1)[:, None]
        for _ in range(60):
            d = X[:, None] - X[None]
            r = (d**2).sum(2) + np.eye(N)
            X += 0.3 / N * (d / r[..., None] ** 2).sum(1) * N ** (-2 / 3)
            X /= np.linalg.norm(X, axis=1)[:, None]
    return X, ConvexHull(X).simplices


if __name__ == "__main__":
    N, seed, amp = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    X, T = sphere(N, seed)
    w = World(T, N)
    i, j = w.E.T
    l0 = 2 * np.arcsin(np.linalg.norm(X[i] - X[j], axis=1) / 2)
    P = np.zeros((w.m, N))
    P[range(w.m), i] = P[range(w.m), j] = l0 / 2
    D = np.zeros((w.m, N))
    D[range(w.m), i], D[range(w.m), j] = 1, -1
    lap = D.T @ D
    H = w.second(l0)
    out = dict(texts=N, pairs=w.m, seed=seed, amp=amp, at_rest=float(abs(w.gap(l0)).max()), symmetric=float(abs(H - H.T).max()))
    e = np.linalg.eigvalsh((H + H.T) / 2)
    out["S_up"], out["S_down"], out["S_flat"] = [int(q) for q in ((e > 1e-9).sum(), (e < -1e-9).sum(), (abs(e) <= 1e-9).sum())]
    # size swaps: sizes with mean zero.  part of them (first waves on a round world) are pushes
    B = np.linalg.svd(np.eye(N) - 1 / N)[0][:, : N - 1]
    f = np.linalg.eigvalsh(B.T @ P.T @ H @ P @ B)
    out["swap_up"], out["swap_down"], out["swap_least"] = int((f > 1e-9).sum()), int((f < -1e-9).sum()), np.round(f[:6], 6).tolist()
    print(out, flush=True)
    a = float(np.mean(l0))
    out["rule"] = []
    for k in (0, 1, 2, 3, 10):
        J = a * (np.eye(w.m) - k * P @ lap @ P.T / a**2) @ H
        ev = np.linalg.eigvals(J)
        out["rule"].append(dict(speed=k, up=int((ev.real > 1e-7).sum()), largest=float(ev.real.max()), turning=float(abs(ev.imag).max()), slowest=float(-np.sort(-ev.real[ev.real < -1e-7])[0]), fastest=float(ev.real.min())))
        print(out["rule"][-1], flush=True)
    json.dump(out, open(f"../data/toe_pass13151_rule_{N}_{seed}_{amp}.json", "w"), indent=1)
