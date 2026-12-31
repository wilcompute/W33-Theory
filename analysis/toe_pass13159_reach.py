"""Pass 13159e: how far does the squeeze of a birth reach?  Quiet round world of N texts, one birth; the squeeze S (old lengths) is fixed by the list.
share_outside = part of the squeeze (sum of squares over pairs) that acts on pairs with an end farther than R from the newborn.  Parallel claim L1257: exactly zero is impossible at finite R."""
import json
import sys

import numpy as np
import toe_pass13159_squeeze as Q
import toe_pass13158_local as L

out = []
for seed in (1, 2):
    f = L.make(seed, 0.01, 0, None)
    f.mend = lambda F: None
    rng = np.random.default_rng(seed)
    for u in rng.permutation(len(f.Y)):
        f.tent(int(u), 0.01 - f.t[u])
    f.tidy()
    q = sorted(f.T)[rng.integers(len(f.T))]
    c = rng.dirichlet(np.full(4, 6.0))
    import copy

    f.grow(q, c)
    S, qo, names, real = f.S
    F = f.frame(np.array(f.Y), np.array(sorted(f.T)), np.array(f.t))
    X = qo @ (S - np.eye(len(S))) @ qo.T  # on waves
    K = real @ X @ F["n"]  # on pairs
    d = np.arccos(np.clip(np.array(f.Y) @ f.Y[-1], -1, 1))
    far = np.array([max(d[a], d[b]) for a, b in names])
    size = np.linalg.norm(K, axis=1)
    for R in (0.8, 1.0, 1.4, 1.8, 2.2, 2.6):
        out.append(dict(seed=seed, R=R, share_outside=float((size[far >= R] ** 2).sum() / (size**2).sum()), pairs_inside=int((far < R).sum()), pairs=len(names)))
        print(out[-1], flush=True)
    print("loudness after", f.last)
json.dump(out, open("../data/toe_pass13159_reach.json", "w"), indent=1)
