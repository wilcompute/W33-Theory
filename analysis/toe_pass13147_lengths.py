"""Pass 13147a: a softer law of space.  Pairs may change their length (Regge 1961).  Space at rest, a clock rate N at every text.  Law: stationary
  sum over texts N_i (K_i - 8 pi M_i),  K_i = half the sum over its pairs of length * missing angle.
Changing N gives: curvature at a text = matter there.  Changing lengths gives how clocks slow down.  Solved to first order around the flat A15 torus,
one unit of mass on a text, even background removed.  Compare N with -M/r on the same torus (Green function of plain space, by Fourier sum)."""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.sparse import bmat, coo_matrix, diags, eye
from scipy.sparse.linalg import splu
from toe_pass13140_cell import torus


def angles(l):
    """dihedral angles of tetrahedra; l[:,(01,02,03,12,13,23)]; angle k belongs to edge k"""
    a = {p: l[:, i] ** 2 for i, p in enumerate(combinations(range(4), 2))}
    g = lambda i, j: a[min(i, j), max(i, j)]
    out = []
    for i, j in combinations(range(4), 2):
        k, m = [x for x in range(4) if x not in (i, j)]
        ej = g(i, j)
        dk, dm = (g(i, k) + ej - g(j, k)) / 2, (g(i, m) + ej - g(j, m)) / 2
        km = (g(i, k) + g(i, m) - g(k, m)) / 2
        c = (km - dk * dm / ej) / np.sqrt((g(i, k) - dk**2 / ej) * (g(i, m) - dm**2 / ej))
        out.append(np.arccos(c))
    return np.stack(out, 1)


if __name__ == "__main__":
    out = []
    for n in map(int, sys.argv[1:]):
        T, X, A = torus("A15", n)
        T = np.array(T, int)
        T.sort(1)
        N = len(X)
        E = np.unique(np.concatenate([T[:, list(p)] for p in combinations(range(4), 2)]), axis=0)
        key = E[:, 0] * N + E[:, 1]
        ie = np.stack([np.searchsorted(key, T[:, a] * N + T[:, b]) for a, b in combinations(range(4), 2)], 1)
        d = X[E[:, 1]] - X[E[:, 0]]
        d -= n * np.round(d / n)
        l0 = np.linalg.norm(d @ A, axis=1)
        L = l0[ie]
        dl = 2 * np.pi - np.bincount(ie.ravel(), angles(L).ravel(), len(E))
        h = 1e-5
        I, J, V = [], [], []
        for f in range(6):
            p = np.zeros(6)
            p[f] = h
            D = -(angles(L + p) - angles(L - p)) / (2 * h)
            for e in range(6):
                I.append(ie[:, e]), J.append(ie[:, f]), V.append(D[:, e])
        Q = coo_matrix((np.concatenate(V), (np.concatenate(I), np.concatenate(J))), shape=(len(E),) * 2).tocsr()
        M = coo_matrix((np.r_[l0, l0] / 2, (np.r_[E[:, 0], E[:, 1]], np.r_[np.arange(len(E))] .repeat(1).tolist() * 2)), shape=(N, len(E))).tocsr()
        B = M @ Q
        m = np.full(N, -1 / N)
        src = 2
        m[src] += 1
        eps = 1e-7
        S = bmat([[Q + eps * eye(len(E)), B.T], [B, -eps * eye(N)]]).tocsc()
        z = splu(S).solve(np.r_[np.zeros(len(E)), 8 * np.pi * m])
        x, u = z[: len(E)], z[len(E) :]
        u -= u.mean()
        res = np.abs(B @ x - 8 * np.pi * m).max()
        # smooth space: -Delta u = 4 pi M (-)  -> u = -G, G on the torus with even background
        k = np.array([q for q in np.ndindex(*(2 * 9 + 1,) * 3)]) - 9
        k = k[(k != 0).any(1)]
        r = X - X[src]
        r -= n * np.round(r / n)
        dist = np.linalg.norm(r, axis=1)
        q = 2 * np.pi * k / n
        q2 = (q**2).sum(1)
        al = 1.2
        from scipy.special import erfc

        G = 4 * np.pi / n**3 * np.array([(np.cos(q @ y) * np.exp(-q2 / 4 / al**2) / q2).sum() for y in r])
        im = np.array(list(np.ndindex(3, 3, 3))) - 1
        for s in im:
            y = np.linalg.norm(r + n * s, axis=1)
            G += np.where(y > 1e-9, erfc(al * y) / np.maximum(y, 1e-9), 0)
        G -= G[dist > 1e-9].mean()
        ok = dist > 0.9
        c = np.polyfit(G[ok], u[ok], 1)
        rows = []
        for a, b in ((0.4, 0.7), (0.7, 1), (1, 1.5), (1.5, 2), (2, 2.5), (2.5, 3), (3, 4)):
            s = (dist >= a) & (dist < b)
            if s.any():
                rows.append([float(dist[s].mean()), float(u[s].mean() - u[dist > n / 2].mean()), float(-(G[s].mean() - G[dist > n / 2].mean()))])
        # stretching of pairs near and far: length change against the clock
        mid = (u[E[:, 0]] + u[E[:, 1]]) / 2
        rec = dict(n=n, texts=N, pairs=len(E), flat=float(abs(dl).max()), law_error=float(res), slope=float(c[0]), corr=float(np.corrcoef(G[ok], u[ok])[0, 1]), rows=rows, symmetric=float(abs(Q - Q.T).max()))
        out.append(rec)
        print({a: (np.round(b, 4).tolist() if a == "rows" else b) for a, b in rec.items()}, flush=True)
    json.dump(out, open("../data/toe_pass13147_lengths.json", "w"), indent=1)
