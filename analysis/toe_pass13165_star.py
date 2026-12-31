"""Pass 13165 D: what kind of space does the star growth of the other track make?

Star growth (interacting_slices_20261231/reconnect.py, uncommitted work of the other track,
re-implemented here from its rule): every tetrahedron at a hub gets a new middle point and
every triangle through the hub is flipped.  We track the hub's link (a sphere of triangles)
and the edges that are born.  Hub removed: is the rest flat or curved?
"""
import json
from collections import defaultdict
from itertools import combinations
import numpy as np
from scipy.sparse import coo_matrix, diags, csr_matrix
from scipy.sparse.linalg import eigsh


def grow(rounds):
    """vertices other than the hub: 0..3 the first tetrahedron.  returns edges, birth round, snapshots"""
    F = [tuple(t) for t in combinations(range(4), 3)]
    edges, birth, n, snap = [(a, b) for a, b in combinations(range(4), 2)], [0] * 4, 4, []
    for r in range(1, rounds + 1):
        bucket = defaultdict(list)
        for f in F:
            c = n; n += 1; birth.append(r)
            for i in f: edges.append((i, c))
            for e in combinations(sorted(f), 2): bucket[e].append(c)
        F = []
        for (i, j), (a, b) in bucket.items():
            edges.append((a, b))
            F += [(i, a, b), (j, a, b)]
        snap.append((n, len(edges), len(F)))
    return n, np.array(edges), np.array(birth), snap


def lap(n, E):
    A = coo_matrix((np.ones(len(E)), (E[:, 0], E[:, 1])), shape=(n, n)); A = (A + A.T).tocsr()
    d = np.asarray(A.sum(1)).ravel()
    return A, d


def balls(A, s, R):
    n = A.shape[0]; seen = np.zeros(n, bool); seen[s] = True; front = seen.copy(); out = [1]
    for _ in range(R):
        front = (A @ front.astype(float) > 0) & ~seen
        if not front.any(): break
        seen |= front; out.append(int(seen.sum()))
    return out


def main():
    out = dict(rows=[])
    for r in range(2, 10):
        n, E, b, snap = grow(r)
        A, d = lap(n, E)
        Dm = diags(1 / np.sqrt(d)); N = Dm @ A @ Dm
        w = np.sort(eigsh(N, k=6, which="LA", return_eigenvectors=False))[::-1] if n > 40 else np.sort(np.linalg.eigvalsh(N.toarray()))[::-1][:6]
        rng = np.random.default_rng(1)
        last = np.nonzero(b == r)[0]
        ecc = [len(balls(A, s, 99)) - 1 for s in rng.choice(last, 5)]
        out["rows"].append(dict(rounds=r, points=n, edges=len(E), faces=snap[-1][2], mean_degree=float(d.mean()), max_degree=int(d.max()),
                                gap_random_walk=float(1 - w[1]), gap2=float(1 - w[4]), eccentricity=ecc))
    # comparison: a flat three-dimensional grid of the same size
    for r in out["rows"]:
        L = max(2, round(r["points"] ** (1 / 3)))
        r["flat_grid_gap"] = float((1 - np.cos(2 * np.pi / L)) / 3)
    n, E, b, _ = grow(10)
    A, d = lap(n, E)
    # return probability of a lazy random walk from random points: power law = flat, stretched/exp = curved
    P = diags(1 / d) @ A
    rng = np.random.default_rng(3)
    S = rng.choice(np.nonzero(b == 8)[0], 24, replace=False)
    X = np.zeros((n, len(S))); X[S, np.arange(len(S))] = 1
    ret = []; Y = X.copy()
    for t in range(1, 129):
        Y = 0.5 * Y + 0.5 * (P.T @ Y)
        ret.append(float(np.mean(Y[S, np.arange(len(S))] / d[S] * d[S])))
    ret = np.array(ret)
    ts = [4, 8, 16, 32, 64, 128]
    out["spectral_dimension"] = [[a, bb, float(-2 * np.log(ret[bb - 1] / ret[a - 1]) / np.log(bb / a))] for a, bb in zip(ts, ts[1:])]
    out["balls"] = [balls(A, int(s), 20) for s in S[:4]]
    out["points_round10"] = n
    json.dump(out, open("../data/toe_pass13165_star.json", "w"), indent=1)
    return out


if __name__ == "__main__":
    o = main()
    for r in o["rows"]: print(r)
    print(o["spectral_dimension"]); print(*o["balls"], sep="\n")
