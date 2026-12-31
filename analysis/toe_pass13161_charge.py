"""Pass 13161b: which second phase may a grain give to light, and what force does it make?
Irregular mesh of flat 4-dimensional blocks.  Phase = -m x own time + e x (sum of link phases along the way) + phase of the light field itself (light lives on links: one number per pair).
(1) a uniform field is an exact answer of the field on ANY mesh;  (2) then moving the texts of the grain leaves the total phase at rest exactly on the bent way
      m (u_out - u_in) = e F (Z_next - Z_before) / 2 ,   and not in free fall;   (3) the repair is exact for every irregular mesh, to first order in e."""
import json

import numpy as np
from scipy.spatial import Delaunay

g = np.diag([-1.0, 1, 1, 1])


def stiff(X, S):
    """light on links: phase of the field = -1/4 F^2 x volume; returns matrix on pairs"""
    at, n = {}, 0
    for q in S:
        for a in range(5):
            for b in range(a + 1, 5):
                k = (min(q[a], q[b]), max(q[a], q[b]))
                if k not in at:
                    at[k] = len(at)
    K = np.zeros((len(at), len(at)))
    for q in S:
        M = np.c_[X[q], np.ones(5)]
        vol = abs(np.linalg.det(M)) / 24
        G = np.linalg.inv(M)[:4].T  # gradients of corner functions
        ids, W = [], []
        for a in range(5):
            for b in range(a + 1, 5):
                i, j = q[a], q[b]
                s = 1 if i < j else -1
                w = np.outer(G[a], G[b])
                W.append(s * (w - w.T))
                ids.append(at[(min(i, j), max(i, j))])
        W = np.array(W)
        U = np.einsum("ab,kbc,cd->kad", g, W, g)
        K[np.ix_(ids, ids)] += -0.5 * vol * np.einsum("kab,lab->kl", W, U)
    return at, K


out = []
for seed in range(4):
    rng = np.random.default_rng(seed)
    F = rng.normal(size=(4, 4)) * 0.35
    F = F - F.T  # lower indices
    e, m, h = 1.0, 1.0, 0.25
    # bent way, made by the rule itself
    lor = lambda a, b: a @ g @ b
    Z = [np.zeros(4), np.array([h, 0.02, 0.01, -0.02])]
    for k in range(4):
        d0 = Z[-1] - Z[-2]  # every step takes the same own time (then the four equations have an answer): (g - c F) u_out = (g + c F) u_in
        tau = np.sqrt(-lor(d0, d0))
        c = e * tau / (2 * m)
        Z.append(Z[-1] + tau * np.linalg.solve(g - c * F, (g + c * F) @ (d0 / tau)))
    path = np.array(Z)
    free = np.array([path[0] + k * (path[1] - path[0]) for k in range(len(path))])
    row = dict(seed=seed)
    mid = path.mean(0)
    rnd = rng.uniform(-1, 1, (260, 4)) * [1.1, 0.9, 0.9, 0.9] + mid
    for name, W in (("bent", path), ("free", free)):
        keep = rnd[np.min(np.linalg.norm(rnd[:, None] - W[None], axis=2), 1) > 0.3]
        X = np.r_[W, keep]
        S = Delaunay(X).simplices
        at, K = stiff(X, S)
        A = np.zeros(len(at))
        for (i, j), k in at.items():
            A[k] = 0.5 * X[i] @ F @ X[j]  # A_mu = 1/2 x^nu F_nu mu along the pair
        hull = set(Delaunay(X).convex_hull.ravel().tolist())
        inner = [k for (i, j), k in at.items() if i not in hull or j not in hull]
        r = K @ A
        row["uniform_field_leftover"] = float(abs(r[inner]).max() / abs(K @ (A * rng.uniform(0.5, 1.5, len(A)))).max())
        row["links_of_way_exist_" + name] = all((k, k + 1) in at for k in range(len(W) - 1))

        def phase(w, charge):
            d = np.diff(w, axis=0)
            own = np.sqrt(-np.einsum("ka,ab,kb->k", d, g, d)).sum()
            return -m * own + charge * sum(0.5 * w[k] @ F @ w[k + 1] for k in range(len(w) - 1))

        for charge in (0.0, e):
            q = []
            for k in range(1, len(W) - 1):
                for a in range(4):
                    w = W.astype(complex)
                    w[k, a] += 1e-30j
                    q.append(phase(w, charge).imag / 1e-30)
            row[f"{name}_way_charge_{charge:g}"] = float(np.linalg.norm(np.array(q).reshape(-1, 4), axis=1).max())
    out.append(row)
    print({k: (float("%.2e" % v) if isinstance(v, float) else v) for k, v in row.items()}, flush=True)
json.dump(out, open("../data/toe_pass13161_charge.json", "w"), indent=1)
