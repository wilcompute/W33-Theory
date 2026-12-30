"""Pass 13151a2: the two-speed rule of rule.py at work, not only near rest.  Start: the lengths of a round list, bumped (smooth waves of size and shape and
noise on every pair).  Steps are backward Euler for the same rule.  Compared with plain greed, S up or S down.   usage: settle.py N SEED AMP"""
import json
import sys

import numpy as np
from toe_pass13151_rule import World, sphere

if __name__ == "__main__":
    N, seed, amp = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    X, T = sphere(N, seed)
    w = World(T, N)
    i, j = w.E.T
    l0 = 2 * np.arcsin(np.linalg.norm(X[i] - X[j], axis=1) / 2)
    rng = np.random.default_rng(100 + seed)
    c = (X[i] + X[j]) / 2
    d = (X[j] - X[i]) / np.linalg.norm(X[j] - X[i], axis=1)[:, None]
    A, B = rng.normal(size=(4, 4)), rng.normal(size=(3, 4))
    wave = np.einsum("ei,ij,ej->e", c, A, c) + (d @ B[0]) * (d @ B[1]) * (1 + c @ B[2])
    b = wave / wave.std() + 0.5 * rng.normal(size=w.m)
    l1 = l0 * (1 + amp * b / b.std())
    D = np.zeros((w.m, N))
    D[range(w.m), i], D[range(w.m), j] = 1, -1
    lap = D.T @ D
    a = l0.mean()
    out = dict(texts=N, pairs=w.m, seed=seed, amp=amp, runs=[])
    for kind in ("rule", "S up", "S down"):
        l, t, dt, rows = l1.copy(), 0.0, 1e-3, []
        g = w.gap(l)
        while len(rows) < 60 and dt > 1e-9 and np.isfinite(g).all() and abs(g).max() > 1e-11:
            rows.append([t, float(np.sqrt((g**2).mean())), float(np.sqrt(((l / l0 - 1) ** 2).mean())), float((l * g).sum())])
            P = np.zeros((w.m, N))
            P[range(w.m), i] = P[range(w.m), j] = l / 2
            M = np.eye(w.m) - 2 * P @ lap @ P.T / a**2 if kind == "rule" else np.eye(w.m) * (1 if kind == "S up" else -1)
            H = w.second(l)
            for _ in range(12):
                x = np.linalg.solve(np.eye(w.m) / dt - a * M @ H, a * M @ g)
                y = l + x
                try:
                    h = w.gap(y) if y.min() > 0 else np.array([np.nan])
                except np.linalg.LinAlgError:
                    h = np.array([np.nan])
                if np.isfinite(h).all() and abs(x / l).max() < 0.1:
                    break
                dt /= 3
            else:
                break
            l, g, t = y, h, t + dt
            dt *= 1.5
        end = float(np.sqrt((g**2).mean())) if np.isfinite(g).all() else None
        out["runs"].append(dict(kind=kind, steps=len(rows), time=t, start=rows[0][1], end=end, rows=rows[::5]))
        print(N, seed, amp, kind, "steps", len(rows), "time", round(t, 3), "imbalance", rows[0][1], "->", end, "bump", rows[0][2], rows[-1][2], "S", rows[0][3], rows[-1][3], flush=True)
    json.dump(out, open(f"../data/toe_pass13151_settle_{N}_{seed}_{amp}.json", "w"), indent=1)
