"""Pass 13164c: the whole glue of nature on one link.   A link carries one 5 x 5 turn made of two blocks, a 3 x 3 turn A (colour) and a 2 x 2 turn B (weak), with det A det B = 1.
That is the group S(U(3) x U(2)): colour, weak turn and one number, with exactly the sixfold glue seen in the charges of quarks.  The number is read from det B (the charge-1 particle).
One single price for the whole turn:  weight exp( b Re tr of the 5 x 5 plaquette ).
Questions: which of the three are tied, which are free, and how strong is the free number?
usage: glue.py L SWEEPS SEED b1 b2 ..."""
import json
import sys
import time

import numpy as np
from numba import njit
from toe_pass13162_colour import table
from toe_pass13163_light import chi, free


@njit(cache=True)
def mm(a, b, n):
    c = np.zeros((n, n), np.complex128)
    for i in range(n):
        for k in range(n):
            for j in range(n):
                c[i, j] += a[i, k] * b[k, j]
    return c


@njit(cache=True)
def staples(U, up, dn, i, m, n):
    S = np.zeros((n, n), np.complex128)
    for v in range(4):
        if v != m:
            j = dn[i, v]
            S += mm(mm(U[up[i, m], v], U[up[i, v], m].conj().T, n), U[i, v].conj().T, n)
            S += mm(mm(U[up[j, m], v].conj().T, U[j, m].conj().T, n), U[j, v], n)
    return S


@njit(cache=True)
def tidy(U, n):
    """back to a unitary block"""
    for a in range(n):
        for b in range(a):
            c = 0j
            for k in range(n):
                c += np.conj(U[b, k]) * U[a, k]
            for k in range(n):
                U[a, k] -= c * U[b, k]
        r = 0.0
        for k in range(n):
            r += abs(U[a, k]) ** 2
        for k in range(n):
            U[a, k] /= np.sqrt(r)


@njit(cache=True)
def det(B):
    return B[0, 0] * B[1, 1] - B[0, 1] * B[1, 0]


@njit(cache=True)
def small_turns(U, S, n, b, size, W):
    """turns of two of the n axes; W = U S"""
    ok = 0
    for p in range(n):
        for q in range(p + 1, n):
            for _ in range(2):
                g = np.random.normal(0, size, 3)
                a = np.sqrt((g**2).sum()) + 1e-300
                f = np.sin(a) / a
                x, y = np.cos(a) + 1j * f * g[2], f * (g[1] + 1j * g[0])
                d = ((x - 1) * W[p, p] + y * W[q, p] - np.conj(y) * W[p, q] + (np.conj(x) - 1) * W[q, q]).real
                if np.random.random() < np.exp(b * d):
                    ok += 1
                    for M in (U, W):
                        for k in range(n):
                            s, t = M[p, k], M[q, k]
                            M[p, k] = x * s + y * t
                            M[q, k] = -np.conj(y) * s + np.conj(x) * t
    return ok


@njit(cache=True)
def run(L, b, sweeps, warm, seed, every):
    np.random.seed(seed)
    up, dn = table(L)
    V = L**4
    A = np.zeros((V, 4, 3, 3), np.complex128)
    B = np.zeros((V, 4, 2, 2), np.complex128)
    for k in range(3):
        A[:, :, k, k] = 1
    for k in range(2):
        B[:, :, k, k] = 1
    out = np.zeros((sweeps // every, 3, 5))
    s3 = s2 = s1 = 0.3
    for s in range(-warm, sweeps):
        k3 = k2 = k1 = 0
        for i in range(V):
            for m in range(4):
                P, Q = staples(A, up, dn, i, m, 3), staples(B, up, dn, i, m, 2)
                X, Y = mm(A[i, m], P, 3), mm(B[i, m], Q, 2)
                k3 += small_turns(A[i, m], P, 3, b, s3, X)
                k2 += small_turns(B[i, m], Q, 2, b, s2, Y)
                x, y = X[0, 0] + X[1, 1] + X[2, 2], Y[0, 0] + Y[1, 1]
                for _ in range(2):
                    d = np.random.normal(0, s1)
                    u, v = np.exp(2j * d), np.exp(-3j * d)
                    if np.random.random() < np.exp(b * ((u - 1) * x + (v - 1) * y).real):
                        k1 += 1
                        A[i, m] *= u
                        B[i, m] *= v
                        x, y = x * u, y * v
        if s < 0:
            s3 *= 1.05 if k3 > 3 * 4 * V else 0.95
            s2 *= 1.05 if k2 > 4 * V else 0.95
            s1 *= 1.05 if k1 > 4 * V else 0.95
        if s % 20 == 0:
            for i in range(V):
                for m in range(4):
                    tidy(A[i, m], 3)
                    tidy(B[i, m], 2)
                    # keep det A det B = 1
                    a = A[i, m]
                    D = a[0, 0] * (a[1, 1] * a[2, 2] - a[1, 2] * a[2, 1]) - a[0, 1] * (a[1, 0] * a[2, 2] - a[1, 2] * a[2, 0]) + a[0, 2] * (a[1, 0] * a[2, 1] - a[1, 1] * a[2, 0])
                    A[i, m] *= np.exp(-1j * np.angle(D * det(B[i, m])) / 3)
        if s >= 0 and s % every == 0:
            for i in range(V):
                for m in range(4):
                    for n in range(4):
                        if n == m:
                            continue
                        for w, (R, T) in enumerate(((1, 1), (1, 2), (2, 2), (2, 3), (3, 3))):
                            X, Y = np.eye(3).astype(np.complex128), np.eye(2).astype(np.complex128)
                            F, G = X.copy(), Y.copy()
                            j = i
                            for _ in range(R):
                                X, Y, j = mm(X, A[j, m], 3), mm(Y, B[j, m], 2), up[j, m]
                            for _ in range(T):
                                X, Y, j = mm(X, A[j, n], 3), mm(Y, B[j, n], 2), up[j, n]
                            j = i
                            for _ in range(T):
                                F, G, j = mm(F, A[j, n], 3), mm(G, B[j, n], 2), up[j, n]
                            for _ in range(R):
                                F, G, j = mm(F, A[j, m], 3), mm(G, B[j, m], 2), up[j, m]
                            X, Y = mm(X, F.conj().T, 3), mm(Y, G.conj().T, 2)
                            out[s // every, 0, w] += det(Y).real
                            out[s // every, 1, w] += (Y[0, 0] + Y[1, 1]).real / 2
                            out[s // every, 2, w] += (X[0, 0] + X[1, 1] + X[2, 2]).real / 3
            out[s // every] /= 12 * V
    return out


if __name__ == "__main__":
    L, sweeps, seed = map(int, sys.argv[1:4])
    c = chi(free(L))
    rows = []
    for b in map(float, sys.argv[4:]):
        t0 = time.time()
        W = run(L, b, sweeps, sweeps // 4, seed, 5)
        k = np.array_split(W, 8)
        row = dict(b=b, free_ratio=float(c[1] / c[0]))
        for q, name in enumerate(("number", "weak", "colour")):
            g = lambda w: chi(-np.log(np.maximum(w[q], 1e-12)))
            J = np.array([g(np.concatenate(k[:i] + k[i + 1 :]).mean(0)) for i in range(8)])
            x, e = g(W.mean(0)), J.std(0) * np.sqrt(7)
            row[name] = dict(chi=x.tolist(), err=e.tolist(), ratio=float(x[1] / x[0]), ratio_err=float((J[:, 1] / J[:, 0]).std() * np.sqrt(7)), plaquette=float(W[:, q, 0].mean()))
            if q == 0:
                row["alpha"], row["alpha_err"] = float(x[1] / c[1] / 4 / np.pi), float(e[1] / c[1] / 4 / np.pi)
        rows.append(row)
        print(b, "alpha %.3f+-%.3f" % (row["alpha"], row["alpha_err"]), {n: [round(row[n]["plaquette"], 3), round(row[n]["chi"][1], 3), round(row[n]["ratio"], 3), round(row[n]["ratio_err"], 3)] for n in ("number", "weak", "colour")}, round(time.time() - t0), flush=True)
        json.dump(rows, open(f"../data/toe_pass13164_glue_{L}_{seed}.json", "w"), indent=1)
