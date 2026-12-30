"""Pass 13149b: gravity waves without repair.  Time is made of blocks too (Regge 1961): every family times one tick tau is cut into four five-cornered
blocks.  All lengths (in space, along time, across) are free; quadratic form of Regge's action, sum area * missing angle, on flat space-time.
Pushing texts in space AND time changes nothing, exactly (4 per text).  A wave = a solution growing or falling by a factor z per tick (time is
counted as a fourth direction of space, so a wave with frequency w shows as z = exp(-w tau); a false growing motion would show as |z| = 1).
Solutions: the form P' (B'/z + A + z B) P is singular; P = random choice of lengths kept.  A true solution does not depend on P: two choices compared.
usage: blocks.py TAU"""
import json
import sys
from itertools import combinations

import numpy as np
from scipy.linalg import eig
from toe_pass13140_cell import cell

P4 = list(combinations(range(5), 2))
T4 = list(combinations(range(5), 3))
ORD = np.array([0.8713, 0.5517, 0.3391])


def simplex(X):
    """one block (5 x 4 places): - sum over triangles dArea/dl_e dAngle/dl_f"""
    s = np.array([((X[j] - X[i]) ** 2).sum() for i, j in P4])

    def parts(l):
        q = np.zeros((5, 5), complex)
        for k, (i, j) in enumerate(P4):
            q[i, j] = q[j, i] = l[k] ** 2
        G = (q[0, 1:, None] + q[0, None, 1:] - q[1:, 1:]) / 2
        gi = np.linalg.inv(G)
        C = np.zeros((5, 5), complex)
        C[1:, 1:] = gi
        C[0, 1:] = C[1:, 0] = -gi.sum(0)
        C[0, 0] = gi.sum()
        ar, an = [], []
        for t in T4:
            a, b, c = q[t[0], t[1]], q[t[1], t[2]], q[t[0], t[2]]
            ar.append(np.sqrt(2 * a * b + 2 * b * c + 2 * a * c - a * a - b * b - c * c) / 4)
            i, j = [v for v in range(5) if v not in t]
            an.append(np.arccos(-C[i, j] / np.sqrt(C[i, i] * C[j, j])))
        return np.array(ar), np.array(an)

    l = np.sqrt(s)
    dA, dT = np.zeros((10, 10)), np.zeros((10, 10))
    for k in range(10):
        h = l.astype(complex)
        h[k] += 1e-40j
        a, b = parts(h)
        dA[:, k], dT[:, k] = a.imag / 1e-40, b.imag / 1e-40
    H = -dA.T @ dT
    return H, parts(l + 0j)[1].real


def form(C, pos, k, tau):
    """C: families as four (cell offset, kind); pos(kind) place in the cell.  returns M[-1], M[0], M[1] (powers of z) and the pushes"""
    ed, blocks, cache = {}, [], {}
    for t in C:
        x = [pos[v[3]] + np.array(v[:3]) for v in t]
        o = np.argsort([y @ ORD for y in x])
        t, x = [t[i] for i in o], [x[i] for i in o]
        for m in range(4):
            V = [(t[i], x[i], 0) for i in range(m + 1)] + [(t[i], x[i], 1) for i in range(m, 4)]
            Y = np.array([[*y, n * tau] for _, y, n in V])
            H, an = simplex(Y)
            r = []
            for i, j in P4:
                a, b = V[i], V[j]
                if (a[2], a[1] @ ORD) > (b[2], b[1] @ ORD):
                    a, b = b, a
                g = tuple(np.subtract(b[0][:3], a[0][:3]).tolist())
                key = (a[0][3], b[0][3], *g, b[2] - a[2])
                d = np.array([*(b[1] - a[1]), (b[2] - a[2]) * tau])
                e = ed.setdefault(key, (len(ed), d))[0]
                r.append((e, np.array(a[0][:3], float), a[2]))
            blocks.append((r, H, an, V))
    n = len(ed)
    M = {q: np.zeros((n, n), complex) for q in (-1, 0, 1)}
    for r, H, an, V in blocks:
        for a in range(10):
            for b in range(10):
                M[r[b][2] - r[a][2]][r[a][0], r[b][0]] += H[a, b] * np.exp(1j * k @ (r[b][1] - r[a][1]))
    K = len(pos)

    def push(z):
        D = np.zeros((n, 4 * K), complex)
        for (a, b, gx, gy, gz, dn), (e, d) in ed.items():
            u = d / np.linalg.norm(d)
            D[e, 4 * a : 4 * a + 4] -= u
            D[e, 4 * b : 4 * b + 4] += u * np.exp(1j * k @ np.array([gx, gy, gz])) * z**dn
        return D

    return M, push, n, K


def waves(C, pos, k, tau, seed=0):
    M, push, n, K = form(C, pos, k, tau)
    z0 = 0.7 * np.exp(0.3j)
    F = lambda z: M[-1] / z + M[0] + M[1] * z
    gauge = abs(F(z0) @ push(z0)).max()
    m = n - 4 * K
    res = []
    for s in range(2):
        R = np.random.default_rng(seed + s).normal(size=(n, m))
        R = np.linalg.qr(R)[0]
        a, b, c = [R.T @ M[q] @ R for q in (-1, 0, 1)]
        O, I = np.zeros((m, m)), np.eye(m)
        # shift the variable z = (1 + y) / (1 - y) is not needed; plain pencil
        w = eig(np.block([[O, I], [-a, -b]]), np.block([[I, O], [O, c]]), right=False)
        res.append(w[np.isfinite(w)])
    x = [z for z in res[0] if 1e-6 < abs(z) < 1e6 and abs(res[1] - z).min() < 1e-5 * max(abs(z), 1e-2)]
    x = np.array(x)
    return x[np.argsort(abs(np.log(abs(x))))] if len(x) else x, gauge, n, K


def untidy(N, seed):
    from toe_pass13147_clock import random_floor

    T, X = random_floor(N, 1.0, seed, 8)
    C = []
    for t in T:
        g = -np.round(X[t] - X[t[0]]).astype(int)
        C.append(tuple((*g[i].tolist(), int(t[i])) for i in range(4)))
    return C, X


if __name__ == "__main__":
    tau = float(sys.argv[1])
    out = []
    C, f, A = cell("A15")
    for d in ([1, 0, 0], [1, 1, 0], [1, 1, 1], [1, 2, 0.6]):
        for kk in (0.2, 0.4, 0.8):
            k = kk * np.array(d) / np.linalg.norm(d)
            z, g, n, K = waves(C, f, k, tau)
            v = -np.log(abs(z)) / tau / kk
            slow = [float(q) for q, y in zip(v, z) if 0 < q < 3 and abs(np.angle(y)) < 1e-4]
            out.append(dict(floor="A15", tau=tau, direction=d, k=kk, lengths=n, pushes=4 * K, gauge_error=float(g), solutions=len(z), slow_waves=slow, on_circle=int((abs(np.log(abs(z))) < 1e-5).sum()), turning=int((abs(np.angle(z)) > 1e-4).sum())))
            print({a: (np.round(b, 5).tolist() if a == "slow_waves" else b) for a, b in out[-1].items()}, flush=True)
    json.dump(out, open(f"../data/toe_pass13149_blocks_{tau}.json", "w"), indent=1)
