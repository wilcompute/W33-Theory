"""Pass 13151e: a round world grown from the smallest list.  Start: 5 texts, all partners, or a round list of FIRST texts.  Birth: a text appears inside the family with most room (largest
ball through its corners, read from its six lengths) with four rough lengths (+- 10 per cent).  Then the two-speed rule of rule.py brings all lengths to
rest.  Then families trade pairs where a fifth text lies inside the ball of a family (that is what the hull does).  Every 'rest' is checked: imbalance and
pushes.  Then marks of a good space.   A birth that gets stuck is tried again with other rough lengths and counted.
usage: birth.py N SEED FIRST"""
import json
import sys

import numpy as np
from scipy.spatial import ConvexHull
from toe_pass13151_rule import World, sphere

if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = np.random.default_rng(seed)
    n0 = int(sys.argv[3])
    if n0 == 5:
        X = np.linalg.qr(np.c_[np.ones(5), rng.normal(size=(5, 4))])[0][:, 1:]
        X = X / np.linalg.norm(X, axis=1)[:, None]
    else:
        X = sphere(n0, seed)[0]
    out = dict(seed=seed, rows=[])
    steps, worst, moved, rough, stuck, row = 0, 0.0, 0.0, [], 0, 0
    while len(X) < N:
        T = np.sort(ConvexHull(X).simplices, 1)
        q = X[T]
        u = np.linalg.solve(q, np.ones((len(T), 4, 1)))[..., 0]
        t = int(np.argmax(np.linalg.norm(u, axis=1)))  # room: cos(radius) = 1/|u|
        rad = np.arccos(1 / np.linalg.norm(u[t]))
        n = len(X)
        z = T[t]
        T2 = np.concatenate([np.delete(T, t, 0), [[*np.delete(z, k), n] for k in range(4)]])
        w = World(T2, n + 1)
        i, j = w.E.T
        new = j == n
        l = np.zeros(w.m)
        l[~new] = 2 * np.arcsin(np.linalg.norm(X[i[~new]] - X[j[~new]], axis=1) / 2)
        g = np.full(w.m, np.nan)
        while not np.isfinite(g).all():
            l[new] = rad * (1 + 0.1 * rng.uniform(-1, 1, 4))
            try:
                g = w.gap(l)
            except np.linalg.LinAlgError:
                pass
        rough.append(float(abs(g).max()))
        D = np.zeros((w.m, n + 1))
        D[range(w.m), i], D[range(w.m), j] = 1, -1
        lap, dt, a = D.T @ D, 0.05, l.mean()
        lost = False
        for it in range(60):
            if abs(g).max() < 1e-10:
                break
            P = np.zeros((w.m, n + 1))
            P[range(w.m), i] = P[range(w.m), j] = l / 2
            M = np.eye(w.m) - 2 * P @ lap @ P.T / a**2
            H = w.second(l)
            while True:
                x = np.linalg.solve(np.eye(w.m) / dt - a * M @ H, a * M @ g)
                try:
                    h = w.gap(l + x)
                except np.linalg.LinAlgError:
                    h = np.array([np.nan])
                if np.isfinite(h).all() and abs(x / l).max() < 0.2:
                    break
                dt /= 3
                if dt < 1e-9:
                    lost = True
                    break
            if lost:
                break
            l, g, dt = l + x, h, dt * 2
        if lost or abs(g).max() > 1e-9:
            stuck, row = stuck + 1, row + 1
            if row > 12:
                print("no birth possible at", n)
                break
            continue
        row = 0
        steps += it
        worst = max(worst, float(abs(g).max()))
        # places read back from lengths: cos of all lengths from the four corners, then outward family by family
        Y = np.full((n + 1, 4), np.nan)
        key = {tuple(e): c for e, c in zip(w.E.tolist(), np.cos(l))}
        c = lambda a, b: key[min(a, b), max(a, b)]
        t0 = w.T[0]
        Y[t0] = np.linalg.cholesky(np.array([[1.0 if a == b else c(a, b) for b in t0] for a in t0]))
        todo = True
        err = 0.0
        while todo:
            todo = False
            for q in w.T:
                k = np.isfinite(Y[q, 0])
                if k.sum() == 3:
                    a = q[k]
                    b = q[~k][0]
                    old = [o for o in w.T if set(a) <= set(o) and b not in o][0]
                    o = [r for r in old if r not in a][0]
                    if not np.isfinite(Y[o, 0]):
                        continue  # side not known yet
                    nrm = np.array([(-1) ** r * np.linalg.det(np.delete(Y[a], r, 1)) for r in range(4)])
                    nrm /= np.linalg.norm(nrm)
                    v = np.linalg.solve(Y[a] @ Y[a].T, np.array([c(int(r), int(b)) for r in a])) @ Y[a]
                    hgt = np.sqrt(max(1 - v @ v, 0)) * nrm
                    Y[b] = v + hgt * (-1 if Y[o] @ nrm > 0 else 1)
                    todo = True
        err = max(abs(np.cos(l) - (Y[i] * Y[j]).sum(1)))
        moved = max(moved, float(err))
        X = Y / np.linalg.norm(Y, axis=1)[:, None]
        if n + 1 in (6, 8, 12, 20, 30, 50, 80, 120, 160, N):
            T = ConvexHull(X).simplices
            w = World(T, n + 1)
            V = 2 * np.pi**2 / (n + 1)
            d = np.arccos(np.clip(X @ X.T, -1, 1)) + 9 * np.eye(n + 1)
            nn = d.min(1) / V ** (1 / 3)
            deg = np.bincount(w.E.ravel(), minlength=n + 1)
            out["rows"].append(dict(texts=n + 1, partners=float(deg.mean()), most=int(deg.max()), nearest=[float(nn.min()), float(nn.mean())], steps=steps / (n + 1 - n0), stuck=stuck, rest=worst, places_fit=moved, rough=float(np.median(rough))))
            print(out["rows"][-1], flush=True)
    json.dump(out, open(f"../data/toe_pass13151_birth_{N}_{seed}_{n0}.json", "w"), indent=1)
