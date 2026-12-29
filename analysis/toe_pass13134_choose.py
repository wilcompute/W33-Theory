"""Pass 13134b: texts that choose their neighbours.  900 texts, no places, everybody starts with 6 random partners.
Acts: a text takes over half the letters of a random partner (errors mu).  With chance c per act it also looks at a
partner of a partner and swaps its least similar partner for that one if it is more similar.
 plain : nothing else.   room R : nobody may be the partner of more than R others.
 seedmap: control, partners start as a true sheet (30 x 30).
Read: dimension from partners (ball growth), largest connected piece, triangles, and from the texts themselves."""
import json
import sys
from multiprocessing import Pool

import numpy as np
from numba import njit
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path

K = 6


@njit(cache=True)
def run(X, nb, indeg, c, room, mu, T, seed):
    np.random.seed(seed)
    N, L = X.shape
    sw = 0
    for _ in range(T * N):
        i = np.random.randint(N)
        a = nb[i, np.random.randint(K)]
        for l in range(L):
            if np.random.random() < 0.5:
                X[i, l] = X[a, l]
            if np.random.random() < mu:
                X[i, l] = np.random.randint(2)
        if np.random.random() < c:
            j = nb[i, np.random.randint(K)]
            z = nb[j, np.random.randint(K)]
            if z == i or indeg[z] >= room:
                continue
            old = False
            for q in range(K):
                if nb[i, q] == z:
                    old = True
            if old:
                continue
            worst, wq, hz = -1, 0, 0
            for l in range(L):
                hz += X[i, l] != X[z, l]
            for q in range(K):
                h = 0
                for l in range(L):
                    h += X[i, l] != X[nb[i, q], l]
                if h > worst:
                    worst, wq = h, q
            if hz < worst:
                indeg[nb[i, wq]] -= 1
                indeg[z] += 1
                nb[i, wq] = z
                sw += 1
    return sw / (T * N)


def look(nb):
    N = len(nb)
    A = np.zeros((N, N), bool)
    A[np.repeat(np.arange(N), K), nb.ravel()] = True
    A |= A.T
    G = shortest_path(csr_matrix(A), unweighted=True)
    core = np.isfinite(G[np.isfinite(G).sum(1).argmax()])
    n = core.sum()
    G = G[np.ix_(core, core)]
    g = np.array([(G <= r).sum(1).mean() for r in range(80)])
    rr = np.array([r for r in range(1, 80) if g[r] < n / 3])
    dim = float(np.polyfit(np.log(rr + 0.5), np.log(g[rr]), 1)[0]) if len(rr) > 2 else None
    f = A.astype(np.float32)
    tri = float(np.trace(f @ f @ f) / max((f.sum(1) * (f.sum(1) - 1)).sum(), 1))
    return dict(joined=float(n / N), dim=dim, across=float(G.max()), mean_steps=float(G.mean()), triangles=tri)


def one(j):
    start, c, room, mu, T, s = j
    r = np.random.default_rng([s, 8])
    N = 900
    if start == "sheet":
        i = np.arange(N).reshape(30, 30)
        nb = np.stack([np.roll(i, v, (0, 1)).ravel() for v in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1))], 1)
    else:
        nb = np.array([r.choice(np.delete(np.arange(N), i), K, False) for i in range(N)])
    X = r.integers(0, 2, (N, 400)).astype(np.int8)
    deg = np.bincount(nb.ravel(), minlength=N)
    out = []
    for q in range(4):
        sw = run(X, nb, deg, c, room, mu, T // 4, 10 * s + q)
        out.append(dict(swaps=float(sw), **look(nb)))
    f = X.astype(np.float32) * 2 - 1
    H = (1 - f @ f.T / 400) / 2
    return dict(start=start, c=c, room=room, mu=mu, T=T, seed=s, partner_difference=float(np.mean([H[i, nb[i]].mean() for i in range(N)])), any_difference=float(H.mean()), stages=out)


if __name__ == "__main__":
    J = [(st, c, room, mu, 800, s) for s in range(int(sys.argv[1])) for st, c, room, mu in (("random", 0.0, 99, 0.01), ("random", 0.01, 99, 0.01), ("random", 0.1, 99, 0.01), ("random", 0.01, 8, 0.01), ("random", 0.1, 8, 0.01), ("random", 0.1, 6, 0.01), ("random", 0.1, 8, 0.05), ("random", 0.01, 8, 0.05), ("sheet", 0.1, 99, 0.01), ("sheet", 0.1, 8, 0.01), ("sheet", 0.01, 8, 0.05))]
    with Pool(5) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13134_choose.json", "w"), indent=1)
    for r in R:
        e = r["stages"][-1]
        print(r["start"], "c", r["c"], "room", r["room"], "mu", r["mu"], "| joined %.2f dim %s across %.0f steps %.1f tri %.2f swaps %.4f" % (e["joined"], None if e["dim"] is None else round(e["dim"], 2), e["across"], e["mean_steps"], e["triangles"], e["swaps"]), "diff %.2f/%.2f" % (r["partner_difference"], r["any_difference"]), "stages", [None if q["dim"] is None else round(q["dim"], 1) for q in r["stages"]], flush=True)
