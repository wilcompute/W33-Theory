"""Pass 13133e: read the map, and the number of directions, from living texts alone.
Neutral copying: a place is overwritten by the text of a neighbour, letters change now and then.
Worlds: ring, square grid, cube grid (all closed) and one with no places at all (any text copies any).
Reader gets only the texts, shuffled: distance = share of letters that differ.
 nearest-text graph (k=2 d-free choice: 6 nearest) -> steps along it -> ball growth -> dimension;
 map: classical scaling of steps, compared with true steps between places.
"""
import json
import sys

import numpy as np
from numba import njit
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path


@njit(cache=True)
def live(X, nb, T, mu, seed):
    np.random.seed(seed)
    N, L = X.shape
    k = nb.shape[1]
    for _ in range(T * N):
        i = np.random.randint(N)
        j = np.random.randint(N) if k == 0 else nb[i, np.random.randint(k)]
        for l in range(L):
            X[i, l] = X[j, l]
        for _ in range(np.random.poisson(mu * L)):
            X[i, np.random.randint(L)] = np.random.randint(2)


@njit(cache=True)
def recomb(X, nb, T, mu, seed):
    """each letter copied from its own random neighbour: texts mix, as genes do"""
    np.random.seed(seed)
    N, L = X.shape
    k = nb.shape[1]
    for _ in range(T * N):
        i = np.random.randint(N)
        a = np.random.randint(N) if k == 0 else nb[i, np.random.randint(k)]
        b = i
        for l in range(L):
            X[i, l] = X[a, l] if np.random.random() < 0.5 else X[b, l]
            if np.random.random() < mu:
                X[i, l] = np.random.randint(2)


def world(d):
    side = {0: 900, 1: 900, 2: 30, 3: 10}[d]
    N = side ** max(d, 1)
    if d == 0:
        return N, np.zeros((N, 0), np.int64), None
    P = np.stack(np.unravel_index(np.arange(N), (side,) * d), 1)
    nb = []
    for a in range(d):
        for s in (1, -1):
            Q = P.copy()
            Q[:, a] = (Q[:, a] + s) % side
            nb.append(np.ravel_multi_index(Q.T, (side,) * d))
    D = np.abs(P[:, None] - P[None])
    D = np.minimum(D, side - D)
    return N, np.stack(nb, 1), D


def read(X, D, k, rng):
    N, L = X.shape
    p = rng.permutation(N)
    X = X[p]
    f = X.astype(np.float32) * 2 - 1
    H = (1 - f @ f.T / L) / 2
    np.fill_diagonal(H, 9)
    H += rng.random(H.shape) * 1e-6
    idx = np.argpartition(H, k, 1)[:, :k]
    A = np.zeros((N, N), bool)
    A[np.repeat(np.arange(N), k), idx.ravel()] = True
    A = A & A.T  # both ways nearest
    G = shortest_path(csr_matrix(A | A.T), unweighted=True)
    big = np.isfinite(G).sum(1).max() / N
    core = np.isfinite(G[np.isfinite(G).sum(1).argmax()])
    G = G[np.ix_(core, core)]
    n = len(G)
    grow = [(G <= r).sum(1).mean() for r in range(0, 60)]
    # local slope between ~ 3 steps and a third of the world
    rr = [r for r in range(2, 60) if grow[r] < n / 3]
    dim = float(np.polyfit(np.log(np.array(rr) + 0.5), np.log(np.array(grow)[rr]), 1)[0]) if len(rr) > 2 else float(np.nan)
    out = dict(joined=float(big), dim=dim, edges=float(A.sum(1).mean()), far=float(G.max()))
    if D is not None:
        q = p[core]
        T = np.sqrt((D[np.ix_(q, q)] ** 2.0).sum(-1))
        u = np.triu_indices(n, 1)
        out["map_match"] = float(np.corrcoef(G[u], T[u])[0, 1])
        out["true_links"] = float(((D[np.ix_(q, q)].sum(-1) <= 2) & A[np.ix_(core, core)]).sum() / max(A[np.ix_(core, core)].sum(), 1))
    return out


def one(d, L, mode, mu, T, seed, k=8):
    rng = np.random.default_rng([seed, d, L])
    N, nb, D = world(d)
    X = rng.integers(0, 2, (N, L)).astype(np.int8)
    (live if mode == "copy" else recomb)(X, nb, T, mu, seed)
    r = dict(d=d, L=L, mode=mode, mu=mu, T=T, seed=seed, **read(X, D, k, rng))
    print({a: (round(b, 3) if isinstance(b, float) else b) for a, b in r.items()}, flush=True)
    return r


if __name__ == "__main__":
    out = []
    for d in (0, 1, 2, 3):
        for mode, L, mu, T in (("copy", 1000, 0.003, 400), ("mix", 1000, 0.01, 400), ("mix", 4000, 0.01, 400)):
            out.append(one(d, L, mode, mu, T, int(sys.argv[1])))
    json.dump(out, open(f"data/toe_pass13133_map_{sys.argv[1]}.json", "w"), indent=1)
