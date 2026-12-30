"""Pass 13150b: blocks of space-time on ROUND worlds.  Einstein's resting world: resting matter on the texts and an even push L = 1.  Every family times one
tick = four five-cornered blocks.  First the exact rest state: lengths, clocks and slanted pairs solve the law of angles (gap area - L volume rests); the
matter on each text follows from the clocks' own law.  Then small motions: factor z per tick; time as fourth direction of space, so |z| = 1 means
growing.  One such motion is true: Einstein's world swells or shrinks (Eddington 1930).  usage: round.py (600|N) SEED TAU"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.spatial import ConvexHull
from toe_pass13149_blocks import P4, T4

P3 = list(combinations(range(4), 2))
IX = {p: k for k, p in enumerate(P4)}
TE = np.array([[IX[t[0], t[1]], IX[t[1], t[2]], IX[t[0], t[2]]] for t in T4])
OP = np.array([[v for v in range(5) if v not in t] for t in T4])


def parts(l):
    """l: blocks x 10.  areas, dArea, angles, volume, dVolume (analytic, so complex steps give second derivatives)"""
    B = len(l)
    q = np.zeros((B, 5, 5), complex)
    for k, (i, j) in enumerate(P4):
        q[:, i, j] = q[:, j, i] = l[:, k] ** 2
    G = (q[:, 0, 1:, None] + q[:, 0, None, 1:] - q[:, 1:, 1:]) / 2
    gi = np.linalg.inv(G)
    V = np.sqrt(np.linalg.det(G)) / 24
    C = np.zeros((B, 5, 5), complex)
    C[:, 1:, 1:] = gi
    C[:, 0, 1:] = C[:, 1:, 0] = -gi.sum(1)
    C[:, 0, 0] = gi.sum((1, 2))
    a = l[:, TE] ** 2
    s = a.sum(2)
    A = np.sqrt(s * s - 2 * (a**2).sum(2)) / 4
    dA = np.zeros((B, 10, 10), complex)
    for k in range(3):
        dA[:, np.arange(10), TE[:, k]] = l[:, TE[:, k]] * (s - 2 * a[:, :, k]) / (8 * A)
    i, j = OP.T
    an = np.arccos(-C[:, i, j] / np.sqrt(C[:, i, i] * C[:, j, j]))
    p, r = np.array(P4).T
    return A, dA, an, V, -V[:, None] * C[:, p, r] * l


def cell600():
    from toe_pass13148_dent import cell600 as c

    x = c()
    return np.asarray(x[0] if isinstance(x, tuple) else x, float)


if __name__ == "__main__":
    kind, seed, tau = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    if kind == "600":
        X = cell600()
        X = X / np.linalg.norm(X, axis=1)[:, None]
    else:
        N = int(kind)
        X = np.random.default_rng(seed).normal(size=(N, 4))
        X /= np.linalg.norm(X, axis=1)[:, None]
        for _ in range(400):
            d = X[:, None] - X[None]
            r = (d**2).sum(2) + np.eye(N)
            X += 0.3 / N * (d / r[..., None] ** 2).sum(1) * N ** (-2 / 3)
            X /= np.linalg.norm(X, axis=1)[:, None]
    N = len(X)
    T = np.sort(ConvexHull(X).simplices, 1)
    E = np.unique(np.concatenate([T[:, list(p)] for p in P3]), axis=0)
    m = len(E)
    key = {tuple(e): k for k, e in enumerate(E.tolist())}
    n = 2 * m + N  # pairs, struts, slanted pairs (lower number early)
    ids, sh, tr, tk = [], [], [], {}
    for t in T.tolist():
        for c in range(4):
            v = [(t[i], 0) for i in range(c + 1)] + [(t[i], 1) for i in range(c, 4)]
            ids.append([m + v[i][0] if v[i][0] == v[j][0] else key[v[i][0], v[j][0]] + (m + N if v[j][1] > v[i][1] else 0) for i, j in P4])
            sh.append([v[i][1] for i, j in P4])
            tr.append([tk.setdefault(tuple((v[k][0], v[k][1] - v[z[0]][1]) for k in z), len(tk)) for z in T4])
    # shift of each triangle's first corner in time
    ids, sh, tr = np.array(ids), np.array(sh), np.array(tr)
    l0 = np.linalg.norm(X[E[:, 0]] - X[E[:, 1]], axis=1) * 1.02
    x = np.r_[l0, np.full(N, tau), np.sqrt(l0**2 + tau**2)]
    ut = np.array([[sh[b, IX[z[0], z[1]]] if True else 0 for z in T4] for b in range(len(ids))])
    h = 1e-30

    def build(x, second=True):
        l = x[ids].astype(complex)
        A, dA, an, V, dV = parts(l)
        gap = 2 * np.pi - np.bincount(tr.ravel(), an.real.ravel(), len(tk))
        fr = an.real / (2 * np.pi - gap[tr])  # every triangle's bending of area shared by angle
        w = gap[tr] * fr
        g = np.bincount(ids.ravel(), (np.einsum("bh,bhk->bk", w, dA.real) - dV.real).ravel(), n)
        if not second:
            return g, V.real.sum(), gap
        # dgap couples blocks through common triangles, also across ticks:  J[tri at time 0, length at time s]
        H = np.zeros((len(ids), 10, 10))
        dth = np.zeros((len(ids), 10, 10))
        for k in range(10):
            y = l.copy()
            y[:, k] += 1j * h
            _, a2, t2, _, v2 = parts(y)
            H[:, :, k] = (np.einsum("bh,bhk->bk", w, a2.imag) - v2.imag) / h
            dth[:, :, k] = t2.imag / h
        H -= np.einsum("bhk,bhl->bkl", dA.real, dth)  # Schlaefli: inside one block the sum is symmetric
        M = {q: np.zeros((n, n)) for q in (-1, 0, 1)}
        a, b = np.repeat(ids, 10, 1).ravel(), np.tile(ids, (1, 10)).ravel()
        s = (np.tile(sh, (1, 10)) - np.repeat(sh, 10, 1)).ravel()
        for q in M:
            k = s == q
            np.add.at(M[q], (a[k], b[k]), H.reshape(len(ids), -1).ravel()[k])
        return g, V.real.sum(), gap, M

    # rest state
    eqs = np.r_[np.arange(m), np.arange(m + N, n)]
    mu = 1e-3
    g, V4, gap, M = build(x)
    for it in range(80):
        r = g[eqs]
        if abs(r).max() < 1e-12:
            break
        S = (M[-1] + M[0] + M[1])[eqs]
        for _ in range(12):
            dx = -S.T @ np.linalg.solve(S @ S.T + mu * abs(r).max() * np.eye(len(eqs)), r)
            with np.errstate(invalid="ignore"):
                y = build(x + dx, False)[0][eqs] if (x + dx).min() > 0 else np.array([np.nan])
            if np.isfinite(y).all() and np.linalg.norm(y) < np.linalg.norm(r):
                x = x + dx
                mu = max(mu / 5, 1e-9)
                break
            mu *= 6
        else:
            break
        g, V4, gap, M = build(x)
    mass = g[m : m + N]
    ck = x[m : m + N]
    size = (V4 / ck.mean() / 2 / np.pi**2) ** (1 / 3)
    print("texts", N, "pairs", m, "steps", it, "law", abs(g[eqs]).max(), "size", size, "clocks", ck.min() / tau, ck.max() / tau, "mass", mass.sum(), "least", mass.min(), "sym", abs(M[1] - M[-1].T).max(), flush=True)
    t0 = ck.mean()
    O, I = np.zeros((n, n)), np.eye(n)
    s0 = 1.3717  # solve near-by first: z = s0 + 1 / th
    th = np.linalg.eigvals(np.linalg.solve(np.block([[-s0 * I, I], [-M[-1], -M[0] - s0 * M[1]]]), np.block([[I, O], [O, M[1]]])))
    w = s0 + 1 / th[abs(th) > 1e-9]
    w = w[(abs(w) > 1e-6) & (abs(w) < 1e6)]
    k = np.log(w) / t0
    circ = (abs(k.real) < 1e-3) & (abs(k.imag) > 1e-2)
    zero = abs(k) <= 1e-2
    line = (abs(k.imag) < 1e-3) & (k.real > 1e-2)
    mix = ~circ & ~zero & (abs(k.imag) >= 1e-3)
    pit = np.sort(k.real[line] ** 2)
    gr = np.sort(k.imag[circ] ** 2)
    print("solutions", len(w), "of", 2 * n, "growing", circ.sum(), np.round(gr, 3)[:30], "at rest", zero.sum(), "mixed", mix.sum())
    print("pitches", np.round(pit[:70], 2).tolist())
    json.dump(dict(texts=N, pairs=m, seed=seed, tau=tau, law=float(abs(g[eqs]).max()), size=float(size), clocks=[float(ck.min() / tau), float(ck.max() / tau)], mass=float(mass.sum()), least_mass=float(mass.min()), solutions=len(w), growing=gr.tolist(), at_rest=int(zero.sum()), mixed=[[float(a.real), float(a.imag)] for a in k[mix]], pitches=pit[:300].tolist()), open(f"../data/toe_pass13150_round_{kind}_{seed}_{tau}.json", "w"), indent=1)
