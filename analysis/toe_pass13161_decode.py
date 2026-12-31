"""Pass 13161d: the force between two errors = the price of the cheapest repair.
Two texts of a closed world show the messages +1 and -1.  A repair is a flow e on the pairs that starts at one and ends at the other.  Three price lists on the SAME random world of N texts:
  square:  sum e^2 (length / area)          -> the repair spreads out: electric law
  count:   sum |e| x length                  -> one string
  gravity: the darkness rule of 13160 (its price has the opposite sign for stretching)
Compared with the smooth closed world.   usage: decode.py N SEED"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.sparse.csgraph import shortest_path
from toe_pass13151_rule import sphere
from toe_pass13160_balance import rules


def electric(T, L):
    """linear functions on flat blocks: -(coupling) = area / length of the pair"""
    n = len(L)
    K = np.zeros((n, n))
    for q in T:
        l2 = L[np.ix_(q, q)] ** 2
        G = (l2[:3, 3:] + l2[3:, :3] - l2[:3, :3]) / 2
        I = np.linalg.inv(G)
        g = np.zeros((4, 4))
        g[:3, :3] = I
        g[3, :3] = g[:3, 3] = -I.sum(0)
        g[3, 3] = I.sum()
        K[np.ix_(q, q)] += g * np.sqrt(np.linalg.det(G)) / 6
    return K


if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    Y, T = sphere(N, seed)
    T = np.sort(T, 1)
    D = np.arccos(np.clip(Y @ Y.T, -1, 1))
    np.fill_diagonal(D, 0.0)
    assert np.isfinite(D).all()
    K = electric(T, 2 * np.sin(D / 2))  # flat blocks between the texts: straight lengths
    I = np.linalg.pinv(K, rcond=1e-10, hermitian=True)
    E, l, H, _ = rules(Y, T)
    a, b = E.T
    C = np.zeros((N, len(E)))
    C[a, np.arange(len(E))] = C[b, np.arange(len(E))] = np.tan(l / 2)
    R = 2 * C @ H @ C.T
    J = np.linalg.pinv((R + R.T) / 2, rcond=1e-9, hermitian=True)
    W = np.full((N, N), np.inf)
    W[a, b] = W[b, a] = l
    line = shortest_path(W)
    x = D[np.triu_indices(N, 1)]
    el, gr, st = (M[np.triu_indices(N, 1)] for M in (I, -2 * 8 * np.pi * J, line))
    # smooth: electric  phi = ((1 - x/pi) cot x) / 4 pi ;  gravity: clock of one grain  -G m (1 - x/pi) cos 2x / sin x   (plus free pushes, removed by projection on both sides)
    with np.errstate(divide="ignore", invalid="ignore"):
        f = (1 - D / np.pi) / np.tan(D) / (4 * np.pi)
        h = -(1 - D / np.pi) * np.cos(2 * D) / np.sin(D)
    use = (x > 2 * np.median(l)) & (x < np.pi - 0.3)
    f, h = f[np.triu_indices(N, 1)], h[np.triu_indices(N, 1)]
    e1 = np.polyfit(f[use], el[use], 1)
    c = np.cos(x)  # what pushes can add between two texts
    e2 = np.linalg.lstsq(np.c_[h[use], c[use], np.ones(use.sum())], gr[use], rcond=None)[0]
    e3 = np.polyfit(x[use], st[use], 1)
    out = dict(N=N, seed=seed, electric=float(e1[0]), electric_scatter=float(np.std(el[use] - np.polyval(e1, f[use])) / np.std(el[use])), gravity=float(e2[0]), gravity_scatter=float(np.std(gr[use] - np.c_[h[use], c[use], np.ones(use.sum())] @ e2) / np.std(gr[use])), string=float(e3[0]), signs_electric=[int((np.linalg.eigvalsh(K) > 1e-9).sum()), int((np.linalg.eigvalsh(K) < -1e-9).sum())], signs_gravity=[int((np.linalg.eigvalsh((R + R.T) / 2) > 1e-9).sum()), int((np.linalg.eigvalsh((R + R.T) / 2) < -1e-9).sum())])
    bins = np.linspace(0.3, 2.8, 14)
    out["curve"] = []
    for p, q in zip(bins, bins[1:]):
        k = (x >= p) & (x < q)
        if k.sum() > 20:
            out["curve"].append([float(x[k].mean()), float((-el[k]).mean()), float((gr[k] - c[k] * e2[1]).mean()), float(st[k].mean()), float((-f[k]).mean()), float(h[k].mean())])
    print({k: v for k, v in out.items() if k != "curve"})
    json.dump(out, open(f"../data/toe_pass13161_decode_{N}_{seed}.json", "w"), indent=1)
