"""Pass 13151b: entanglement of balls of space-TIME (time counted as a fourth direction of space).  Ball of fixed content in D dimensions: surface =
flat (1 - R r^2 / (2 D (D + 2))): 1/30 for D = 3, 1/48 for D = 4.  Summed over all places: const - c x sum of R, which is Einstein's whole action.
Test: N texts thrown on the round four-dimensional world, partners by touching; cut pairs of balls of n texts against the true and the flat surface.
usage: four.py N SEED"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.optimize import brentq
from scipy.spatial import ConvexHull

if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(N, 5))
    X /= np.linalg.norm(X, axis=1)[:, None]
    T = ConvexHull(X).simplices
    k = np.unique(np.concatenate([np.minimum(T[:, a], T[:, b]).astype(np.int64) * N + np.maximum(T[:, a], T[:, b]) for a, b in combinations(range(5), 2)]))
    a, b = k // N, k % N
    c = rng.normal(size=(1500, 5))
    c /= np.linalg.norm(c, axis=1)[:, None]
    F = lambda x: (2 - 3 * np.cos(x) + np.cos(x) ** 3) / 4  # share of the world within distance x
    out = dict(texts=N, seed=seed, partners=2 * len(k) / N, rows=[])
    s = (8 * np.pi**2 / 3 / N) ** 0.25
    rows = {n: [] for n in (30, 60, 120, 240, 480, 960, N // 4, N // 2)}
    for x in c:
        h = np.empty(N, int)
        h[np.argsort(-(X @ x))] = np.arange(N)
        lo, hi = np.minimum(h[a], h[b]), np.maximum(h[a], h[b])
        for n in rows:
            rows[n].append(((lo < n) & (hi >= n)).sum())
    for n, v in rows.items():
        r = brentq(lambda x: F(x) - n / N, 0, np.pi)
        true = 2 * np.pi**2 * (np.sin(r) / s) ** 3
        flat = 2 * np.pi**2 * (2 * n / np.pi**2) ** 0.75
        rr = (2 * n / np.pi**2) ** 0.5 * s * s
        out["rows"].append(dict(texts=n, per_true=float(np.mean(v) / true), per_flat=float(np.mean(v) / flat), error=float(np.std(v) / 1500**0.5 / true), true_over_flat=float(true / flat), formula=float(1 - 12 * rr / 48)))
        print({p: round(q, 4) for p, q in out["rows"][-1].items()})
    json.dump(out, open(f"../data/toe_pass13151_four_{N}_{seed}.json", "w"), indent=1)
