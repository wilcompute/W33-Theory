"""Pass 13161g: which worlds can still give birth?  Level front of N texts at time t in the round growing world (expansion prescribed, rate 1 when t is large).
A newborn is put on the bulge of a random family; asked: do all waves of the new list have a healthy mass (13160)?  One number should decide: distance between partners / distance light goes while the world grows e-fold.
usage: pace.py N TRIES TIME"""
import json
import sys

import numpy as np
import toe_pass13158_local as L
import toe_pass13160_level as V
from scipy.spatial import ConvexHull
from toe_pass13151_rule import sphere

N, tries = int(sys.argv[1]), int(sys.argv[2])
w, rng, rows = L.make(1, 0.005, 5, None), np.random.default_rng(3), []
for t in (float(sys.argv[3]),):
    ok, size = [], []
    for k in range(tries):
        Y, T = sphere(N, k + 1)
        q = T[rng.integers(len(T))]
        c = rng.dirichlet(np.full(4, 12.0))
        y = c @ Y[q]
        y /= np.linalg.norm(y)
        h = np.linalg.solve(Y[q].T, y).sum()
        z = np.tanh(t) * h
        size.append(np.mean([np.arccos(Y[a] @ Y[b]) for a in q for b in q if a < b]) * np.cosh(t) * np.tanh(t))
        if z >= 1:  # the family's plane is no longer in the world at this place
            ok.append(False)
            continue
        Y2, tt = np.r_[Y, [y]], np.r_[np.full(N, t), np.arctanh(z) + 0.003]
        T2 = [tuple(int(v) for v in x) for x in np.sort(ConvexHull(Y2).simplices, 1)]
        try:
            m = V.masses(Y2, T2, tt, w)
            ok.append(bool(m[0] > 0))
        except (AssertionError, ValueError, np.linalg.LinAlgError):
            ok.append(False)
    rows.append(dict(texts=N, t=t, spacing_over_horizon=float(np.median(size)), healthy=int(sum(ok)), tries=tries, each=[[float(a), bool(b)] for a, b in zip(size, ok)]))
    print({k: v for k, v in rows[-1].items() if k != "each"}, flush=True)
json.dump(rows, open(f"../data/toe_pass13161_pace_{N}_{sys.argv[3]}.json", "w"), indent=1)
