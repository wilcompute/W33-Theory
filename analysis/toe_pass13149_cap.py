"""Pass 13149a: does entanglement follow the surface in a CURVED world made of texts?  Round world of 5880 texts, electron with the self-made compass
(13145, partner list only).  Balls of N texts (fixed number = fixed volume): on a sphere they have less surface than in flat space.  Entropy from the
polar part of M (Chebyshev, only the columns of the ball).  Flat comparison: A15 with the same recipe.  usage: cap.py A15|PAIRFILE SEED"""
import json
import sys
from multiprocessing import Pool

import numpy as np
import toe_pass13145_frames as F
from scipy.optimize import brentq
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

DEG = 170


def h2(s):
    q = np.clip((1 + s.astype(float)) / 2, 1e-9, 1 - 1e-9)
    return float(-2 * (q * np.log(q) + (1 - q) * np.log(1 - q)).sum())


def chunk(a):
    M, cols, lo, hi, c = a
    M = M.astype(np.complex64)
    Mh = M.conj().T.tocsr()
    n = M.shape[0]
    X = np.zeros((n, len(cols)), np.complex64)
    X[cols, np.arange(len(cols))] = 1
    op = lambda Y: (Mh @ (M @ Y)) * np.float32(2 / (hi - lo)) - Y * np.float32((hi + lo) / (hi - lo))
    a0, a1 = X, op(X)
    out = c[0] * a0 + c[1] * a1
    for k in range(2, len(c)):
        a0, a1 = a1, 2 * op(a1) - a0
        out += np.float32(c[k]) * a1
    return M @ out


if __name__ == "__main__":
    flat = sys.argv[1] == "A15"
    if flat:
        from itertools import combinations

        from toe_pass13140_cell import torus

        T, X0, _ = torus("A15", 9)
        e0 = np.array(sorted({tuple(sorted(q)) for t in T for q in combinations(map(int, t), 2)}))
        F.load = lambda p: (e0, len(X0))
    w = F.world(sys.argv[1])
    if flat:  # sea without states at zero energy: every way round the box costs a sign
        e, U = w["e"], w["U"].copy()
        g = np.round((X0[e[:, 1]] - X0[e[:, 0]]) / 9).astype(int)
        adj = [[] for _ in X0]
        for p in np.where((g == 0).all(1))[0]:
            a, b = e[p]
            adj[a].append((b, U[p]))
            adj[b].append((a, U[p].conj().T))
        G = {0: np.eye(2)}
        todo = [0]
        for a in todo:
            for b, u in adj[a]:
                if b not in G:
                    G[b] = G[a] @ u
                    todo.append(b)
        G = np.array([G[a] for a in range(len(X0))])
        tr = np.einsum("pxy,pyz,pxz->p", G[e[:, 0]], U, G[e[:, 1]].conj()).real / 2
        print("inside", tr[(g == 0).all(1)].min(), [sorted(set(np.round(tr[(abs(g) == np.eye(3, dtype=int)[x]).all(1)], 2))) for x in range(3)])
        want = (-1.0) ** abs(g).sum(1)
        w["U"] = U * (np.sign(tr) * want)[:, None, None]
    keep = F.splu

    def grab(M, **k):
        w["M"] = M
        raise StopIteration

    F.splu = grab
    try:
        F.electron(w, True)
    except StopIteration:
        pass
    M = w["M"].tocsr()
    n = w["n"]
    hi = float(eigsh(M.conj().T @ M, 1, which="LA", return_eigenvectors=False)[0]) * 1.02
    lo = 0.03
    x = np.cos(np.pi * (np.arange(2000) + 0.5) / 2000)
    f = 1 / np.sqrt((hi - lo) / 2 * x + (hi + lo) / 2)
    c = [float(2 / 2000 * (f * np.cos(k * np.arccos(x))).sum()) for k in range(DEG)]
    c[0] /= 2
    e = w["e"]
    A = coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(n, n))
    A = (A + A.T).tocsr()
    from scipy.sparse import diags

    v = None if flat else eigsh(diags(np.asarray(A.sum(1)).ravel()) - A, 5, sigma=-1e-3)[1][:, 1:]
    if not flat:
        v /= np.linalg.norm(v, axis=1)[:, None]
    sizes = [33, 63, 111, 191, 263, 413, 600, 900, 1300]
    rows = []
    rng = np.random.default_rng(int(sys.argv[2]))
    with Pool(2) as pool:
        for cen in rng.choice(n, 1):
            far = np.linalg.norm((X0 - X0[cen] - 0.13 + 4.5) % 9 - 4.5, axis=1) if flat else -(v @ v[cen])
            o = np.argsort(far)[: sizes[-1]]
            cols = np.stack([2 * o, 2 * o + 1], 1).ravel()
            Y = np.concatenate(pool.map(chunk, [(M, q, lo, hi, c) for q in np.array_split(cols, 12)]), 1)
            P = Y[cols]
            for N in sizes:
                s = np.linalg.svd(P[: 2 * N, : 2 * N], compute_uv=False)
                b = np.zeros(n, bool)
                b[o[:N]] = True
                rows.append(dict(centre=int(cen), texts=N, S=h2(np.minimum(s, 1)), cut=int((b[e[:, 0]] ^ b[e[:, 1]]).sum()), top=float(s.max())))
                print(rows[-1], flush=True)
    json.dump(dict(texts=int(n), world="flat" if flat else "round", highest=hi, rows=rows), open(f"../data/toe_pass13149_cap_{'flat' if flat else 'round'}_{sys.argv[2]}.json", "w"), indent=1)
