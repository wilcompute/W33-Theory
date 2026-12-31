"""Pass 13159d: the size of G by counting.  If the whole entropy of an edge, area / 4G, is entanglement across the edge, then
     G = area / (4 x entanglement):   so the spacing of the texts in Planck lengths follows from the number of kinds of waves.
Here: entanglement of ONE scalar wave field over the edge of regions in random worlds of texts (partners from the hull of the round world, weights = dual area / length, dual volumes),
with the true area of the cut.  Unit: spacing a = (volume per text)^(1/3).  s = entanglement per a^2."""
import json
import sys

import numpy as np
from scipy.spatial import ConvexHull, Voronoi
from toe_pass13151_rule import sphere


def flat_world(N, seed):
    """random tidy texts in a periodic box: weights from Voronoi cells (exact dual areas)"""
    rng = np.random.default_rng(seed)
    L = N ** (1 / 3)
    X = rng.random((N, 3)) * L
    sh = np.array(list(np.ndindex(3, 3, 3))) - 1
    for it in range(4):  # Lloyd: move to the middle of the cell
        P = (X[None] + sh[:, None] * L).reshape(-1, 3)
        V = Voronoi(P)
        o = 13 * N
        X = np.array([V.vertices[V.regions[V.point_region[o + i]]].mean(0) for i in range(N)]) % L
    P = (X[None] + sh[:, None] * L).reshape(-1, 3)
    V = Voronoi(P)
    A = np.zeros((N, N))
    D, G = np.zeros((N, N)), np.zeros((N, N))
    vol = np.zeros(N)
    for (p, q), r in zip(V.ridge_points, V.ridge_vertices):
        for p, q in ((p, q), (q, p)):
            if 13 * N <= p < 14 * N:
                z = V.vertices[r]
                c = z.mean(0)
                area = 0.5 * np.linalg.norm(np.cross(z - c, np.roll(z, -1, 0) - c), axis=1).sum()
                d = np.linalg.norm(P[p] - P[q])
                i, j = p - 13 * N, q % N
                A[i, j] += area
                D[i, j] += area / d
                k = sh[q // N]  # a wave changes sign once round the box in y or z: no wave without pitch, which would spoil the count
                G[i, j] += area / d * (-1) ** abs(k[1]) * (-1) ** abs(k[2])
                vol[i] += area * d / 6
    return X, L, (A + A.T) / 2, (D + D.T) / 2, (G + G.T) / 2, vol


def entropy(K, inside):
    w, v = np.linalg.eigh(K)
    w = np.sqrt(np.maximum(w, 1e-6))
    Q, P = (v / (2 * w)) @ v.T, (v * (w / 2)) @ v.T
    n = np.sqrt(np.maximum(np.linalg.eigvals(Q[np.ix_(inside, inside)] @ P[np.ix_(inside, inside)]).real, 0.25 + 1e-13))
    return float(((n + 0.5) * np.log(n + 0.5) - (n - 0.5) * np.log(n - 0.5)).sum())


if __name__ == "__main__":
    out = []
    for N in (300, 600, 1000):
        for seed in range(2):
            X, L, A, D, G, vol = flat_world(N, seed)
            K = np.diag(D.sum(1)) - G
            K = K / np.sqrt(np.outer(vol, vol))
            inside = np.where(X[:, 0] < L / 2)[0]
            mask = np.zeros(N, bool)
            mask[inside] = True
            jag = A[np.ix_(mask, ~mask)].sum()
            S = entropy(K, inside)
            flat = 2 * L * L
            out.append(dict(N=N, seed=seed, volume=float(vol.sum() / N), per_flat_area=S / flat, per_true_area=float(S / jag), cut_pairs=int((A[np.ix_(mask, ~mask)] > 0).sum()), per_pair=float(S / (A[np.ix_(mask, ~mask)] > 0).sum())))
            print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in out[-1].items()}, flush=True)
    s = float(np.mean([r["per_flat_area"] for r in out if r["N"] == 1000]))
    table = []
    for name, fields in (("gravity waves alone", 2), ("light and gravity waves", 4), ("all known kinds, 126 ways to swing", 126)):
        a2 = 4 * s * fields  # a^2 / G
        table.append(dict(name=name, fields=fields, spacing_in_planck_lengths=a2**0.5, tremble=1 / a2**0.5))
        print(table[-1])
    json.dump(dict(runs=out, s=s, table=table), open("../data/toe_pass13159_size.json", "w"), indent=1)
