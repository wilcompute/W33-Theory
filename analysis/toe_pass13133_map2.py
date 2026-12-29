"""Pass 13133e2: controls for map reading and fossils.
 ruler : the same reader given the true distances between places (what a perfect text would give)
 copy k: pure copiers again, reader allowed more neighbours (8, 40, 120)
 share : how much of the text is taken from the neighbour per act (.5 mix ... 1 copy)
 fossil: ring or sheet whose texts are kept every few rounds; does the reader find one direction more?"""
import json
import sys

import numpy as np
from numba import njit
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from toe_pass13133_map import live, read, recomb, world


@njit(cache=True)
def part(X, nb, T, mu, share, seed):
    np.random.seed(seed)
    N, L = X.shape
    k = nb.shape[1]
    for _ in range(int(T * N)):
        i = np.random.randint(N)
        a = nb[i, np.random.randint(k)]
        for l in range(L):
            if np.random.random() < share:
                X[i, l] = X[a, l]
            if np.random.random() < mu:
                X[i, l] = np.random.randint(2)


def slope(H, k):
    """same reader as map.read but on any table of differences"""
    N = len(H)
    H = H.copy().astype(float)
    np.fill_diagonal(H, 9e9)
    H += np.random.default_rng(0).random(H.shape) * 1e-6
    idx = np.argpartition(H, k, 1)[:, :k]
    A = np.zeros((N, N), bool)
    A[np.repeat(np.arange(N), k), idx.ravel()] = True
    A &= A.T
    G = shortest_path(csr_matrix(A), unweighted=True)
    core = np.isfinite(G[np.isfinite(G).sum(1).argmax()])
    G = G[np.ix_(core, core)]
    grow = np.array([(G <= r).sum(1).mean() for r in range(60)])
    rr = np.array([r for r in range(2, 60) if grow[r] < len(G) / 3])
    dim = float(np.polyfit(np.log(rr + 0.5), np.log(grow[rr]), 1)[0]) if len(rr) > 2 else None
    return dict(joined=float(core.mean()), dim=dim, far=float(G.max()))


def ham(X):
    f = X.astype(np.float32) * 2 - 1
    return (1 - f @ f.T / X.shape[1]) / 2


if __name__ == "__main__":
    s = int(sys.argv[1])
    rng = np.random.default_rng(s)
    out = []

    def say(**r):
        out.append(r)
        print({a: (round(b, 3) if isinstance(b, float) else b) for a, b in r.items()}, flush=True)

    for d in (1, 2, 3):
        N, nb, D = world(d)
        say(test="ruler", d=d, **slope(np.sqrt((D**2.0).sum(-1)), 8))
        for sh in (0.5, 0.8, 0.95, 1.0):
            X = rng.integers(0, 2, (N, 2000)).astype(np.int8)
            part(X, nb, 400, 0.01, sh, s)
            for k in (8, 40) if sh < 1 else (8, 40, 120):
                say(test="share", d=d, share=sh, **{"k": k, **read(X, D, k, rng)})
    for d, side, snaps, gap in ((1, 80, 16, 4.0), (1, 80, 16, 1.0), (2, 12, 10, 4.0), (2, 12, 10, 1.0)):
        N = side**d
        P = np.stack(np.unravel_index(np.arange(N), (side,) * d), 1)
        nb = np.stack(
            [np.ravel_multi_index(((P + v) % side).T, (side,) * d) for a in range(d) for v in (np.eye(d, dtype=int)[a], -np.eye(d, dtype=int)[a])], 1
        )
        X = rng.integers(0, 2, (N, 2000)).astype(np.int8)
        part(X, nb, 400, 0.01, 0.5, s)
        F = [X.copy()]
        for q in range(snaps - 1):
            part(X, nb, gap, 0.01, 0.5, 100 * s + q)
            F.append(X.copy())
        H = ham(np.concatenate(F))
        one = ham(F[-1])
        say(test="fossil", d=d, gap=gap, side=side, snaps=snaps, step_in_space=float(np.mean([one[i, nb[i, 0]] for i in range(N)])), step_in_time=float(np.mean((F[-1] != F[-2]))), alone=slope(one, 8)["dim"], **slope(H, 10 if d == 1 else 14))
    json.dump(out, open(f"data/toe_pass13133_map2_{s}.json", "w"), indent=1)
