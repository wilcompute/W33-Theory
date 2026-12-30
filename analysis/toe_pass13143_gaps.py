"""Pass 13143e: two flying mistakes.  Two gaps (missing texts) in a perfect floor.  Exact least discomfort of both together, over all pairs of
absorbing partners, minus the sum of the two alone: the force between them.  Then the quantum problem of two alike gaps (each jumps to a
partner's place with strength t), total momentum zero, lowest level compared with two gaps that ignore each other."""
import json
import sys

import numpy as np
from scipy.sparse import coo_matrix, diags, eye
from scipy.sparse.linalg import eigsh
from toe_pass13140_cell import torus
from toe_pass13140_defect import World
from toe_pass13142_flight import bonds
from toe_pass13143_expand import deaths, part

if __name__ == "__main__":
    pat = sys.argv[1]
    n = 4
    T, X, A = torus(pat, n)
    k = len(X) // n**3
    W = World(T, 0)
    P = part(W)
    o = [v + k * 21 for v in range(k)]
    one = [min(x[0] for x in deaths(W, v, P)) for v in o]
    kind = lambda v: v % k
    V, rows = {}, []
    for v in o:
        near = set(P[v]) | {b for a in P[v] for b in P[a]}
        near -= {v}
        best = {u: 10**9 for u in near}
        for c, w, st, new in deaths(W, v, P):
            for t in st:
                W.sub(t)
            for t in new:
                W.add(t)
            Q = part(W)
            for u in near:
                if c < best[u]:
                    q = deaths(W, u, Q)
                    if q:
                        best[u] = min(best[u], c + min(x[0] for x in q))
            for t in new:
                W.sub(t)
            for t in st:
                W.add(t)
        for u, e in best.items():
            d = X[u] - X[v]
            d = d - n * np.round(d / n)
            cell = tuple(int(x) for x in (np.floor(X[u] + 1e-9) - np.floor(X[v] + 1e-9) + n // 2) % n - n // 2)
            V[kind(v), kind(u), cell] = e - one[kind(v)] - one[kind(u)]
            rows.append([kind(v), kind(u), float(np.linalg.norm(d @ A)), u in P[v], int(e), int(e - one[kind(v)] - one[kind(u)])])
    hist = {}
    for r in rows:
        hist.setdefault("partners" if r[3] else "next", {}).setdefault(r[5], 0)
        hist["partners" if r[3] else "next"][r[5]] += 1
    asym = max(abs(V[a, b, c] - V.get((b, a, tuple(-x for x in c)), V[a, b, c])) for a, b, c in V)
    print(pat, "alone", one, "together minus alone (value: how many places)", hist, "order check", asym, flush=True)
    for a, b, c in list(V):  # either order of removal is allowed: keep the smaller
        m = (b, a, tuple(-x for x in c))
        V[a, b, c] = V[m] = min(V[a, b, c], V.get(m, 99))
    out = dict(alone=[int(x) for x in one], together={a: {str(x): y for x, y in sorted(b.items())} for a, b in hist.items()}, order_check=int(asym), two=[])
    B, _, f, _ = bonds(pat)
    e = np.array(one, float)
    for N in (6, 8):
        G = np.array(list(np.ndindex(N, N, N)))
        num = lambda a, b, R: ((R[..., 0] % N * N + R[..., 1] % N) * N + R[..., 2] % N) * k * k + a * k + b
        I, J = [], []
        for a, b, *s in B:
            for c in range(k):
                I += [num(a, c, G), num(c, a, G)]
                J += [num(b, c, G - s), num(c, b, G + s)]
        I, J = np.concatenate(I), np.concatenate(J)
        S = N**3 * k * k
        hop = coo_matrix((np.ones(len(I)), (I, J)), shape=(S, S)).tocsr()
        ex = np.empty(S, int)
        for a in range(k):
            for b in range(k):
                ex[num(a, b, G)] = num(b, a, -G)
        Pm = coo_matrix((np.ones(S), (np.arange(S), ex)), shape=(S, S)).tocsr()
        base = (e[:, None] + e[None, :]).ravel()
        U0 = np.tile(base, N**3)
        same = num(np.arange(k)[:, None], np.arange(k)[:, None], np.zeros((1, 3), int)).ravel()
        pot = np.zeros(S)
        for (a, b, c), v in V.items():
            pot[num(a, b, np.array(c))] = v
        dist = np.empty(S)
        for a in range(k):
            for b in range(k):
                d = (G + f[b] - f[a] + N / 2) % N - N / 2
                dist[num(a, b, G)] = np.linalg.norm(d @ A, axis=1)
        for t in (0.02, 0.1, 0.3):
            free = diags(U0) - t * hop
            hard = np.zeros(S)
            hard[same] = 50
            r = dict(N=N, t=t, free=float(eigsh(free, 1, which="SA", return_eigenvectors=False)[0]))
            for lab, H in (("bounce only", free + diags(hard)), ("alike", free + diags(hard + pot)), ("exclusive", free + diags(hard + pot) + 25 * (eye(S) + Pm))):
                w, u = eigsh(H, 1, which="SA")
                r[lab] = [float(w[0]), float((u[:, 0] ** 2 * dist).sum())]
            out["two"].append(r)
            print("  ", {a: np.round(b, 4).tolist() for a, b in r.items()}, "mean distance if spread out %.2f" % dist.mean(), flush=True)
    json.dump(out, open(f"../data/toe_pass13143_gaps_{pat}.json", "w"), indent=1)
