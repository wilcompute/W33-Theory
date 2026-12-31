"""Pass 13156a: shared light and MOVING matter.  Weak gravity, all of space-time.  G = bend table of space-time (ten numbers), k.G = 0 (conserved).  Matter = grains that move; every grain measures the bend
that belongs to its own clock, u.G.u, and holds it: u.G.u = its mass density.  Three judges:
 'every window': light around every window alone, darkness = sum of squares of all bends (Riemann^2 = 4 G.G - (tr G)^2 up to a border term).
 'moment': the picture of one moment only (13155), bend of space held.
 'together': the light around all windows that share a pair is added first and squared then: darkness = G.G.
Question: is Einstein (G = T, T = mass u u) the state at rest of the judge?  Solved for single waves (w, q) by linear algebra, no use of the answer.     usage: moving.py"""
import json

import numpy as np

ETA = np.diag([-1.0, 1, 1, 1])
S = [(a, b) for a in range(4) for b in range(a, 4)]
B = np.array([(np.outer(np.eye(4)[a], np.eye(4)[b]) + np.outer(np.eye(4)[b], np.eye(4)[a])) / 2 for a, b in S])  # upper indices


def rest(k, u, rho, a, b):
    """at rest of a G.G + b (tr G)^2 among all G with k.G = 0, u.G.u = rho"""
    low = lambda G: ETA @ G @ ETA
    Q = np.array([[a * np.sum(low(x) * y) + b * np.trace(ETA @ x) * np.trace(ETA @ y) for y in B] for x in B])
    con = np.array([np.r_[x @ (ETA @ k), (ETA @ u) @ x @ (ETA @ u)] for x in B]).T
    n = len(con)
    K = np.block([[2 * Q, con.T], [con, np.zeros((n, n))]])
    r = np.r_[np.zeros(10), np.zeros(4), rho]
    s, *_ = np.linalg.lstsq(K, r, rcond=1e-11)
    err = np.linalg.norm(K @ s - r)
    null = np.linalg.svd(K)[2][np.linalg.matrix_rank(K, tol=1e-9) :]
    return np.einsum("i,ijk->jk", s[:10], B), float(err), float(np.abs(null[:, :10]).max()) if len(null) else 0.0


rng = np.random.default_rng(0)
rows = []
for v in (0.0, 0.1, 0.3, 0.6, 0.9):
    r = dict(speed=v, every_window=[], together=[], moment=[], unsolved=[], other_solutions=[])
    for _ in range(200):
        q, d = rng.normal(size=3), rng.normal(size=3)
        d /= np.linalg.norm(d)
        g = 1 / np.sqrt(1 - v * v)
        u = g * np.r_[1, v * d]
        k = np.r_[v * d @ q, q]  # lump carried along: w = v.q
        T = np.outer(u, u)
        for nm, (a, b) in (("together", (1, 0)), ("every_window", (4, -1))):
            G, err, more = rest(k, u, 1.0, a, b)
            r[nm].append(np.linalg.norm(G - T) / np.linalg.norm(T))
            if nm == "together":
                r["unsolved"].append(err)
                r["other_solutions"].append(more)
        # moment: the wave part of space-space stress is not seen at one moment
        n = q / np.linalg.norm(q)
        P = np.eye(3) - np.outer(n, n)
        t = T[1:, 1:]
        tt = P @ t @ P - P * np.trace(P @ t) / 2
        r["moment"].append(np.linalg.norm(tt) / np.linalg.norm(T))
    rows.append({a: (float(np.max(b)) if a != "speed" else b) for a, b in r.items()} | dict(every_window_mean=float(np.mean(r["every_window"])), moment_mean=float(np.mean(r["moment"]))))
    print({a: float("%.3g" % b) for a, b in rows[-1].items()})
# a grain that is forced off the straight line: k.T != 0, then no G with the held bend alone; how much extra stress does the judge invent?
bend = []
for x in (0.0, 0.05, 0.2):
    q = np.array([1.0, 0.4, -0.3])
    u = np.r_[1, 0.3, 0, 0] / np.sqrt(1 - 0.09)
    k = np.r_[0.3 * q[0] + x, q]
    G, err, _ = rest(k, u, 1.0, 1, 0)
    bend.append([x, float(np.linalg.norm(G - np.outer(u, u)) / np.linalg.norm(np.outer(u, u))), float((ETA @ G @ ETA * G).sum())])
print("density that does not travel with the grains (mismatch w - v.q, stress invented, darkness; darkness of free matter = 1):", np.round(bend, 4).tolist())
json.dump(dict(rows=rows, forced=bend), open("../data/toe_pass13156_moving.json", "w"), indent=1)
