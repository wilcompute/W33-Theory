"""Pass 13161f: can a lost piece of the world be told from the rest?   Balanced world at rest (13160).  A ball of texts is erased, with every length that touches it.
Known: the list, and the stretch u of all texts outside.  Unknown: stretch and weights inside.  The rules of the rim texts mix both; what is left after the unknown stretch is removed are
(number of rim texts) numbers about the weights inside.
(1) one lost grain: place and weight found back?  (2) two lost grains?  (3) how much worse does an error of the outside numbers get (noise 1e-3, 1e-2, 1e-1 of the largest stretch)?
usage: lost.py N SEED"""
import json
import sys

import numpy as np
from scipy.optimize import nnls
from toe_pass13151_rule import sphere
from toe_pass13160_balance import rules

N, seed = int(sys.argv[1]), int(sys.argv[2])
Y, T = sphere(N, seed)
T = np.sort(T, 1)
E, l, H, _ = rules(Y, T)
a, b = E.T
C = np.zeros((N, len(E)))
C[a, np.arange(len(E))] = C[b, np.arange(len(E))] = np.tan(l / 2)
R = 2 * C @ H @ C.T / (8 * np.pi)
R = (R + R.T) / 2
rng, out = np.random.default_rng(seed), []


def world(m0):
    """balance the given weights with grains on the other side of the world"""
    m = m0.copy()
    c = m0 @ Y
    near = np.argsort(Y @ c)[:14]
    w, left = nnls(Y[near].T, -c)
    assert left < 1e-9
    m[near] += w
    return m, np.linalg.lstsq(R, m, rcond=1e-9)[0], near


for radius in (0.5, 0.8, 1.1):
    for trial in range(10):
        o = rng.normal(size=4)
        o /= np.linalg.norm(o)
        lost = np.where(np.arccos(np.clip(Y @ o, -1, 1)) < radius)[0]
        rest = np.setdiff1d(np.arange(N), lost)
        rim = rest[np.abs(R[np.ix_(rest, lost)]).max(1) > 1e-12]
        hidden = rng.choice(lost, 2, replace=False)
        for many in (1, 2):
            m0 = np.zeros(N)
            m0[hidden[:many]] = rng.uniform(0.5, 1.5, many)
            m, u, far = world(m0)
            for noise in (0.0, 1e-3, 1e-2, 1e-1):
                v = u + noise * abs(u).max() * rng.normal(size=N)
                hole = np.r_[lost, rim]
                G = R[np.ix_(hole, lost)]
                U, s, _ = np.linalg.svd(G)
                L = U[:, int((s > 1e-10 * s[0]).sum()) :].T  # combinations of rules without the lost stretch
                data = L @ (-(R[np.ix_(hole, rest)] @ v[rest]))
                # rule: R_hole,lost u_lost + R_hole,rest u_rest = m_hole ,  m = 0 on the rim
                A = -L[:, : len(lost)]
                cov = L @ R[np.ix_(hole, rest)]
                W = np.linalg.pinv(np.linalg.cholesky(cov @ cov.T))
                A2, d2 = W @ A, W @ data
                # one grain: best single text
                w = (A2 * d2[:, None]).sum(0) / (A2**2).sum(0)
                r = np.linalg.norm(d2[:, None] - A2 * w, axis=0)
                k = int(np.argmin(r))
                row = dict(radius=radius, lost=len(lost), rim=len(rim), grains=many, noise=noise)
                if many == 1:
                    row.update(right=bool(lost[k] == hidden[0]), off_by=float(np.arccos(np.clip(Y[lost[k]] @ Y[hidden[0]], -1, 1))), weight_error=float(abs(w[k] / m0[hidden[0]] - 1)))
                else:
                    best = (np.inf,)
                    for p in range(len(lost)):
                        for q in range(p):
                            x, res, *_ = np.linalg.lstsq(A2[:, [p, q]], d2, rcond=None)
                            e = np.linalg.norm(A2[:, [p, q]] @ x - d2)
                            if e < best[0]:
                                best = (e, p, q, x)
                    row.update(right=bool({lost[best[1]], lost[best[2]]} == set(hidden)), total_error=float(abs(best[3].sum() / m0.sum() - 1)))
                out.append(row)
    q = [r for r in out if r["radius"] == radius]
    for many in (1, 2):
        for noise in (0.0, 1e-3, 1e-2, 1e-1):
            z = [r for r in q if r["grains"] == many and r["noise"] == noise]
            print("lost %d-%d rim ~%d" % (min(r["lost"] for r in z), max(r["lost"] for r in z), np.mean([r["rim"] for r in z])), "grains", many, "noise", noise, "right", sum(r["right"] for r in z), "of", len(z), "error of weight", "%.1e" % np.median([r.get("weight_error", r.get("total_error")) for r in z]), flush=True)
json.dump(out, open(f"../data/toe_pass13161_lost_{N}_{seed}.json", "w"), indent=1)
