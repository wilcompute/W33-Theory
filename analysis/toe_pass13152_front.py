"""Pass 13152f: larger lists.  (1) rule with clocks and one heavy text on a flat floor of N texts: how far has Newton's bending come after hidden time t?
Clock part of the rule without memory: n' = - (P'E + m) = -(W n + m).  Reached: the clock of a text has half its final depth (compared with the far mean).
(2) waves: lowest 12 and 24 of K (sparse).   usage: front.py N SEED"""
import json
import sys

import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import splu
from toe_pass13152_time import floor

if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    import toe_pass13152_time as t

    t.dense = lambda *a: None  # no full table for large lists
    X, s, en, V, l, ids, h = floor(N, seed)
    m = len(l)
    H = sp.csr_matrix((h.ravel(), (ids[:, :, None].repeat(6, 2).ravel(), ids[:, None].repeat(6, 1).ravel())), (m, m))
    P = sp.csr_matrix((np.r_[l, l] / 2, (np.r_[range(m), range(m)], np.r_[en[:, 0], en[:, 1]])), (m, N))
    W = (P.T @ H @ P).tocsc()
    W = (W + W.T) / 2
    c = int(np.argmin(((X - 0.5) ** 2).sum(1)))
    mass = np.full(N, -1.0 / N)
    mass[c] += 1
    d = X - X[c]
    d = np.linalg.norm((d - np.round(d)) * s, axis=1)
    ref = splu(W + sp.eye(N) * 1e-9).solve(-mass)
    ref -= ref.mean()
    k = (d > 1.5) & (d < 0.3 * s)
    z = np.linalg.lstsq(np.c_[1 / d[k], np.ones(k.sum()), d[k] ** 2], ref[k], rcond=None)[0]
    out = dict(texts=N, pairs=m, seed=seed, newton=float(z[0] * 4 * np.pi * 2), rows=[])
    n, time, dt = np.zeros(N), 0.0, 0.002
    shells = [2, 3, 4, 5, 6, 7]
    while time < 40:
        lu = splu((sp.eye(N) + dt * W).tocsc())
        for _ in range(8):
            n = lu.solve(n - dt * mass)
            time += dt
            # force = slope of depth between shells: content pulled so far inside r
            f = [float((n[(abs(d - r - 0.7) < 0.5)].mean() - n[(abs(d - r + 0.7) < 0.5)].mean()) / (ref[(abs(d - r - 0.7) < 0.5)].mean() - ref[(abs(d - r + 0.7) < 0.5)].mean())) for r in shells if r + 1.3 < s / 2]
            out["rows"].append([time, *f])
        dt *= 1.7
    R = np.array(out["rows"])
    half = [float(np.interp(0.5, R[:, i + 1], R[:, 0])) for i in range(R.shape[1] - 1)]
    out["shells"], out["half_time"] = shells[: len(half)], half
    out["power"] = float(np.polyfit(np.log(shells[: len(half)]), np.log(half), 1)[0])
    print({a: b for a, b in out.items() if a != "rows"}, flush=True)
    json.dump(out, open(f"../data/toe_pass13152_front_{N}_{seed}.json", "w"), indent=1)
