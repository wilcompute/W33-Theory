"""Pass 13151a3: the two-speed rule with clocks and matter, small changes on a flat floor of N random texts.  S = sum N_mean l gap - sum m N.  With
y = dl + l (mean clock change) the imbalance is E = H y.  Rule: pairs dl = a E - size swaps (as before); clocks dn_i = -b (sum over pairs of i of (l/2) E
- own curvature + m_i): a text compares its clock with its partners' and is held back by its matter.  All readings are local.
Rest must be the static law: own curvature = m, dl/l = - mean clock change (13147), clock = Newton.  usage: matter.py N SEED"""
import json
import sys

import numpy as np
from toe_pass13147_clock import random_floor
from toe_pass13151_rule import OPP, P3

if __name__ == "__main__":
    N, seed = int(sys.argv[1]), int(sys.argv[2])
    T, X = random_floor(N, 1.0, seed, 8)
    T = np.asarray(T)
    s = N ** (1 / 3)
    X, idx, ids, L, box = np.asarray(X), {}, [], [], 1.0
    for t in T:
        r = []
        for a, b in P3:
            i, j = t[a], t[b]
            c = np.round(X[j] - X[i]).astype(int)
            if (j, i) < (i, j) or (i == j and tuple(c) < (0, 0, 0)):
                i, j, c = j, i, -c
            v = (X[j] - X[i] - c) * s
            k = (int(i), int(j), *c.tolist())
            if k not in idx:
                idx[k] = len(idx)
                L.append(np.linalg.norm(v))
            r.append(idx[k])
        ids.append(r)
    ids, l, m = np.array(ids), np.array(L), len(L)
    en = np.array([k[:2] for k in idx])
    H = np.zeros((m, m))
    for k in range(6):
        q = (l[ids] + 1e-30j * (np.arange(6) == k)) ** 2
        G = np.empty((len(q), 3, 3), complex)
        for a in range(3):
            G[:, a, a] = q[:, a]
        for a, b, z in ((0, 1, 3), (0, 2, 4), (1, 2, 5)):
            G[:, a, b] = G[:, b, a] = (q[:, a] + q[:, b] - q[:, z]) / 2
        gi = np.linalg.inv(G)
        C = np.empty((len(q), 4, 4), complex)
        C[:, 1:, 1:], C[:, 0, 1:], C[:, 1:, 0], C[:, 0, 0] = gi, -gi.sum(1), -gi.sum(1), gi.sum((1, 2))
        i, j = P3[OPP].T
        th = np.arccos(-C[:, i, j] / np.sqrt(C[:, i, i] * C[:, j, j])).imag / 1e-30
        np.add.at(H, (ids, ids[:, [k] * 6]), -th)
    H = (H + H.T) / 2
    P = np.zeros((m, N))
    np.add.at(P, (range(m), en[:, 0]), l / 2)
    np.add.at(P, (range(m), en[:, 1]), l / 2)
    D = np.zeros((m, N))
    np.add.at(D, (range(m), en[:, 0]), 1)
    np.add.at(D, (range(m), en[:, 1]), -1)
    e = np.linalg.eigvalsh(H)
    M = np.eye(m) - 2 * P @ (D.T @ D) @ P.T
    mass = np.full(N, -1.0 / N)
    c = int(np.argmin(((X - 0.5) ** 2).sum(1)))
    mass[c] += 1
    W = P.T @ H @ P
    # rule as one linear flow of (dl, n)
    J = np.block([[M @ H, M @ H @ P], [np.zeros((N, m)), -W]])
    ev = np.linalg.eigvals(J)
    src = np.r_[np.zeros(m), -mass]
    x, dt, rng = np.zeros(m + N), 0.01, np.random.default_rng(seed)
    x[:m] = 0.05 * l * rng.normal(size=m)  # start: lengths wrong at random, clocks all alike
    x[m:] = 0
    tr = []
    for it in range(45):
        x = np.linalg.solve(np.eye(m + N) - dt * J, x + dt * src)
        n, y = x[m:], x[:m] + P @ x[m:]
        tr.append([it, float(abs(H @ y).max()), float(abs(P.T @ H @ x[:m] - mass).max())])
        dt *= 1.6
    n = n - n.mean()
    ref = -np.linalg.pinv(W, hermitian=True) @ mass
    d = X - X[c]
    d = np.linalg.norm((d - np.round(d)) * s, axis=1)
    k = (d > 1.5) & (d < 0.33 * s)
    # Newton's clock in the same box (sum of plane waves), content 1 per text, 4 pi G = mass / 2: least squares slope
    out = dict(texts=N, pairs=m, seed=seed, S_up=int((e > 1e-8).sum()), S_down=int((e < -1e-8).sum()), S_flat=int((abs(e) <= 1e-8).sum()), rule_up=int((ev.real > 1e-7).sum()), largest=float(ev.real.max()), start=tr[0], end=tr[-1], clock_error=float(abs(n - ref).max() / np.ptp(ref)), deepest_at_matter=bool(np.argmin(n) == c))
    g = 2 * np.pi * np.stack(np.meshgrid(*[np.arange(-9, 10)] * 3, indexing="ij"), -1).reshape(-1, 3)
    g = g[(g**2).sum(1) > 0]
    f = np.array([-(np.cos(g @ (q - X[c])) / (g**2).sum(1)).sum() for q in X]) / s
    z = np.polyfit(f[k], n[k], 1)
    out["newton_slope"], out["newton_corr"] = float(z[0]), float(np.corrcoef(f[k], n[k])[0, 1])
    print(out, flush=True)
    json.dump(out, open(f"../data/toe_pass13151_matter_{N}_{seed}.json", "w"), indent=1)
