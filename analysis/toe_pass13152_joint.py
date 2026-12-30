"""Pass 13152g: clocks that answer first (clocked.py) together with the chord ruler and weighted trade of the parallel track (papers/life section 08zze_chords, L799-L804).
Round worlds.  Size part: arc  dl = l/2 (s_i + s_j)  or chord  dl = tan(l/2) (s_i + s_j).  Trade plain or divided by the weight w = -P'HP 1.
usage: joint.py N SEED"""
import json
import sys

import numpy as np
from toe_pass13151_rule import World, sphere
from toe_pass13152_time import share

if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    X, T = sphere(N, seed)
    w = World(T, N)
    i, j = w.E.T
    l = 2 * np.arcsin(np.linalg.norm(X[i] - X[j], axis=1) / 2)
    H = w.second(l)
    H = (H + H.T) / 2
    out = dict(texts=N, seed=seed, pairs=w.m, rows=[])
    for ruler in ("arc", "chord"):
        P, D = share(w.E, l if ruler == "arc" else 2 * np.tan(l / 2), N)
        A = P.T @ H
        W = A @ P
        e = np.linalg.eigvalsh(W)
        cut = 1e-8
        K = H - A.T @ np.linalg.pinv(W, rcond=1e-9, hermitian=True) @ A
        eK = np.linalg.eigvalsh((K + K.T) / 2)
        for trade in ("plain", "weighted"):
            q = -W.sum(1)
            B = P @ np.diag(q.mean() / q if trade == "weighted" else np.ones(N)) @ D.T
            for k in (0.3, 10, 100):
                g = np.linalg.eigvals(K - k * B @ B.T @ H).real
                out["rows"].append(dict(ruler=ruler, trade=trade, k=k, W=[int((e > cut).sum()), int((e < -cut).sum()), int((abs(e) <= cut).sum())], K_up=int((eK > cut).sum()), waves=int((eK < -cut).sum()), least_weight=float(q.min() / q.mean()), growing=int((g > 1e-6 * max(1, k)).sum()), largest=float(g.max())))
                print(out["rows"][-1], flush=True)
    json.dump(out, open(f"../data/toe_pass13152_joint_{N}_{seed}.json", "w"), indent=1)
