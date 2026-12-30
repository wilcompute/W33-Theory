"""Pass 13145d: what stops a clump?  Discomfort of k gaps together (13144) plus the electric energy if every gap carries one charge.
Potential of a unit charge on the A15 floor (torus 8^3, neutral background removed), clump = the k closest texts around the best centre."""
import json

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import cg
from toe_pass13140_cell import torus
from toe_pass13142_flight import bonds

if __name__ == "__main__":
    c = [x[1] for x in json.load(open("../data/toe_pass13144_clump_A15.json"))["least"]]
    B, K, f, A = bonds("A15")
    n = 8
    G = np.array(list(np.ndindex(n, n, n)))
    num = lambda g, p: ((g[:, 0] % n * n + g[:, 1] % n) * n + g[:, 2] % n) * K + p
    E = np.array([f[b] + np.array(q) - f[a] for a, b, *q in B])
    w = 6 * K / (E**2).sum() / 2 * 1.0
    I = np.concatenate([num(G, a) for a, *_ in B])
    J = np.concatenate([num(G + np.array(q), b) for a, b, *q in B])
    N = n**3 * K
    H = coo_matrix((np.full(len(I), w), (I, J)), shape=(N, N)).tocsr()
    H = diags(np.asarray(H.sum(1)).ravel()) - H
    X = np.repeat(G, K, 0) + np.tile(f, (n**3, 1))
    best = {}
    for p in range(K):
        o = int(num(np.array([[4, 4, 4]]), p)[0])
        r = np.linalg.norm(X - X[o], axis=1)
        for cen in (X[o], X[o] + 0.25, (X[o] + X[np.argsort(r)[1]]) / 2):
            near = np.argsort(np.linalg.norm(X - cen, axis=1))[:9]
            pot = []
            for a in near:
                q = np.full(N, -1 / N)
                q[a] += 1
                y, _ = cg(H, q, rtol=1e-8)
                pot.append(y - y.mean())
            P = np.array([[x[b] for b in near] for x in pot])
            for k in range(1, 10):
                u = P[:k, :k].sum() / 2
                best[k] = min(best.get(k, 9e9), float(u))
    U = [0] + [best[k] for k in range(1, 10)]
    print("electric energy of k charges", np.round(U, 4).tolist(), "k^(5/3) law", np.round([x / U[1] for x in U], 2).tolist())
    out = dict(clump=c, electric=U, sizes=[])
    for g in np.arange(0, 60.1, 1):
        t = [a + g * b for a, b in zip(c, U)]
        per = [t[k] / k for k in range(1, 10)]
        k = int(np.argmin(per)) + 1
        stable = [k for k in range(1, 10) if all(t[k] <= t[a] + t[k - a] + 1e-9 for a in range(1, k // 2 + 1))]
        out["sizes"].append([float(g), k, stable])
    last = None
    for g, k, st in out["sizes"]:
        if (k, st) != last:
            print("charge^2", g, "cheapest per gap", k, "do not split", st)
        last = (k, st)
    json.dump(out, open("../data/toe_pass13145_drop.json", "w"), indent=1)
