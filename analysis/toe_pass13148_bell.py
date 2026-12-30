"""Pass 13148d2: dents on finer round worlds.  Same law as dent.py, solved with sparse tables: unknown lengths x, clocks u, pushes s:
  Q x + Q M' u + T D s = - w^2 T x,   M Q x = 0,   D' T x = 0.   Worlds: 600-cell (check of dent.py), and the round world of 5880 texts drawn on the
sphere without folds (13147).  usage: bell.py 600 | bell.py spread N SHIFT | bell.py FAMILIES PLACES SHIFT"""
import json
import sys

import numpy as np
from scipy.sparse import bmat, coo_matrix, csc_matrix, eye
from scipy.sparse.linalg import LinearOperator, eigs, splu
from toe_pass13148_dent import PR, cell600, sphere_angles

if __name__ == "__main__":
    if sys.argv[1] == "600":
        v, T = cell600()
        want = 40
    elif sys.argv[1] == "spread":
        # N texts pushed apart on the sphere, families = the empty round blocks between them (convex hull)
        from scipy.spatial import ConvexHull, cKDTree

        N = int(sys.argv[2])
        v = np.random.default_rng(1).normal(size=(N, 4))
        v /= np.linalg.norm(v, axis=1)[:, None]
        for it in range(300):
            q, i = cKDTree(v).query(v, 16)
            u = v[:, None] - v[i[:, 1:]]
            v = v + 0.05 * (20 / N) * (u / q[:, 1:, None] ** 4).sum(1) * (20 / N) ** (1 / 3) * 0.1
            v /= np.linalg.norm(v, axis=1)[:, None]
        T = np.sort(ConvexHull(v).simplices, 1)
        want = 46
    else:
        from toe_pass13147_sphere import orient

        T = np.loadtxt(sys.argv[1], int)
        T = orient(np.unique(T, return_inverse=True)[1].reshape(-1, 4))
        v = np.loadtxt(sys.argv[2])
        want = 46
    n = len(v)
    ea = np.sort(np.stack([T[:, p] for p in PR], 1), 2)
    key = ea[..., 0] * n + ea[..., 1]
    uq, ie = np.unique(key, return_inverse=True)
    ie = ie.reshape(-1, 6)
    E = np.stack([uq // n, uq % n], 1)
    m = len(E)
    c = (v[E[:, 0]] * v[E[:, 1]]).sum(1)
    l = np.arccos(c)
    L = l[ie]
    miss = abs(2 * np.pi - np.bincount(ie.ravel(), sphere_angles(L + 0j).real.ravel(), m)).max()
    dA = np.stack([sphere_angles(L + 1e-40j * np.eye(6)[k]).imag / 1e-40 for k in range(6)], 2)
    # change of metric in the middle of each family, in the flat space touching the sphere there
    mid = v[T].sum(1)
    mid /= np.linalg.norm(mid, axis=1)[:, None]
    p = v[T] / (v[T] @ mid[:, :, None])  # seen from the centre, onto the touching space
    B = np.linalg.svd(mid[:, None, :])[2][:, 1:]
    p = p @ B.transpose(0, 2, 1)
    d = np.stack([p[:, j] - p[:, i] for i, j in PR], 1)
    ld = np.linalg.norm(d, axis=2)
    S = np.stack([d[..., 0] ** 2, d[..., 1] ** 2, d[..., 2] ** 2, 2 * d[..., 0] * d[..., 1], 2 * d[..., 0] * d[..., 2], 2 * d[..., 1] * d[..., 2]], 2)
    H = np.linalg.solve(S, 2 * (ld**2 / L)[:, :, None] * np.eye(6)[None])
    vol = abs(np.linalg.det(p[:, 1:] - p[:, :1])) / 6
    vol *= 2 * np.pi**2 / vol.sum()
    t = H[:, :3].sum(1)
    g = np.array([1, 1, 1, 2, 2, 2])
    Ts = (np.einsum("tai,taj,a->tij", H, H, g) - np.einsum("ti,tj->tij", t, t)) * vol[:, None, None] / 4
    I, J = np.repeat(ie, 6, 1).ravel(), np.tile(ie, (1, 6)).ravel()
    Q = -coo_matrix((dA.ravel(), (I, J)), shape=(m, m)).tocsc()
    K = coo_matrix((Ts.ravel(), (I, J)), shape=(m, m)).tocsc()
    r = np.arange(m)
    M = coo_matrix((np.r_[l, l] / 2, (np.r_[E[:, 0], E[:, 1]], np.r_[r, r])), shape=(n, m)).tocsc()
    tb = np.linalg.svd(v[:, None, :])[2][:, 1:]  # three directions at each text
    a = -np.einsum("ec,ekc->ek", v[E[:, 1]], tb[E[:, 0]]) / np.sin(l)[:, None]
    b = -np.einsum("ec,ekc->ek", v[E[:, 0]], tb[E[:, 1]]) / np.sin(l)[:, None]
    D = coo_matrix((np.r_[a.ravel(), b.ravel()], (np.tile(np.repeat(r, 3), 2), np.r_[(3 * E[:, :1] + np.arange(3)).ravel(), (3 * E[:, 1:] + np.arange(3)).ravel()])), shape=(m, 3 * n)).tocsc()
    print("texts", n, "pairs", m, "missing angle", miss, "Q on movement", abs(Q @ D).max(), "mean pair", l.mean(), flush=True)
    MQ, DK = M @ Q, D.T @ K
    sg = float(sys.argv[3]) if len(sys.argv) > 3 else 5.0
    # tiny numbers on the diagonal: six turns of the whole sphere are no push at all
    A = bmat([[Q + sg * K, MQ.T, DK.T], [MQ, -1e-9 * eye(n), None], [DK, None, -1e-9 * eye(3 * n)]]).tocsc()
    lu = splu(A)
    N = A.shape[0]
    f = lambda y: lu.solve(np.r_[-(K @ y[:m]), np.zeros(N - m)])
    w = lambda y: f(np.asarray(y).ravel())
    th = eigs(LinearOperator((N, N), matvec=w, dtype=float), want, ncv=3 * want, return_eigenvectors=False)
    # (Q + sg K) x + .. = (sg - w2) K x  ->  A^-1 (-K x) = x / (w2 - sg)
    w2 = sg + 1 / th
    w2 = w2[np.argsort(w2.real)]
    near = [float(x.real) for x in w2]
    groups = [(float(np.mean(near[a:b])), float(np.std(near[a:b])), b - a) for a, b in ((0, 10), (10, 34)) if len(near) >= b]
    print("lowest 10, next 24: mean, spread", np.round(groups, 3).tolist())
    lev = []
    for x in w2:
        if lev and abs(x.real - lev[-1][0] / lev[-1][1]) < 0.012 * abs(x):
            lev[-1][0] += float(x.real)
            lev[-1][1] += 1
        else:
            lev.append([float(x.real), 1])
    lev = [(a / b, b) for a, b in lev]
    print("imag", abs(w2.imag).max(), [(round(a, 3), b) for a, b in lev])
    json.dump(dict(texts=n, pairs=m, mean_pair=float(l.mean()), missing=float(miss), levels=lev, groups=groups, all=near, imag=float(abs(w2.imag).max())), open(f"../data/toe_pass13148_bell_{n}{'s' if sys.argv[1] == 'spread' else ''}.json", "w"), indent=1)
