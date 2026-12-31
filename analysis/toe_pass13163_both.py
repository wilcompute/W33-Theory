"""Pass 13163b: one kind of link for light and colour.   A link carries a 2 x 2 unitary turn = number e^{i a} times a turn U of SU(2); only the product counts, so (a, U) and (a + pi, -U) are the same link (in nature the glue is sixfold).
Weight exp(strength x half the real trace).  We ask: is the number inside (the determinant, e^{2 i a}) free while the whole turn stays tied?
usage: both.py L SWEEPS SEED b1 b2 ...       table: both.py turns"""
import json
import sys
import time

import numpy as np
from numba import njit
from toe_pass13162_colour import at, dag, mul, table


@njit(cache=True)
def run(L, beta, sweeps, warm, seed, every):
    np.random.seed(seed)
    up, dn = table(L)
    V = L**4
    U = np.zeros((V, 4, 4))
    U[:, :, 0] = 1
    A = np.zeros((V, 4))
    out = np.zeros((sweeps // every, 2, 5))
    su = sa = 0.4
    for s in range(-warm, sweeps):
        ku = ka = 0
        for i in range(V):
            for m in range(4):
                S = np.zeros((6, 4))
                b = np.zeros(6)
                k = 0
                for n in range(4):
                    if n != m:
                        j = dn[i, n]
                        q = mul(mul(at(U, up[i, m], n), dag(at(U, up[i, n], m))), dag(at(U, i, n)))
                        r = mul(mul(dag(at(U, up[j, m], n)), dag(at(U, j, m))), at(U, j, n))
                        for z in range(4):
                            S[k, z] = q[z]
                            S[k + 1, z] = r[z]
                        b[k] = A[up[i, m], n] - A[up[i, n], m] - A[i, n]
                        b[k + 1] = -A[up[j, m], n] - A[j, m] + A[j, n]
                        k += 2
                for hit in range(3):
                    T = np.zeros(4)
                    for q6 in range(6):
                        T += np.cos(A[i, m] + b[q6]) * S[q6]
                    t = (T[0], T[1], T[2], T[3])
                    g = np.random.normal(0, su, 3)
                    a = np.sqrt((g**2).sum()) + 1e-300
                    f = np.sin(a) / a
                    N = mul((np.cos(a), f * g[0], f * g[1], f * g[2]), at(U, i, m))
                    if np.random.random() < np.exp(beta * (mul(N, t)[0] - mul(at(U, i, m), t)[0])):
                        c = np.sqrt(N[0] ** 2 + N[1] ** 2 + N[2] ** 2 + N[3] ** 2)
                        for z in range(4):
                            U[i, m, z] = N[z] / c
                        ku += 1
                    x = A[i, m] + np.random.normal(0, sa)
                    d = 0.0
                    u = at(U, i, m)
                    for q6 in range(6):
                        w = mul(u, (S[q6, 0], S[q6, 1], S[q6, 2], S[q6, 3]))[0]
                        d += w * (np.cos(x + b[q6]) - np.cos(A[i, m] + b[q6]))
                    if np.random.random() < np.exp(beta * d):
                        A[i, m] = x % (2 * np.pi)
                        ka += 1
        if s < 0:
            su *= 1.05 if ku > 1.5 * 4 * V else 0.95
            sa *= 1.05 if ka > 1.5 * 4 * V else 0.95
        elif s % every == 0:
            for i in range(V):
                for m in range(4):
                    for n in range(m):
                        for w, (R, Q) in enumerate(((1, 1), (1, 2), (2, 2), (2, 3), (3, 3))):
                            X = Y = (1.0, 0.0, 0.0, 0.0)
                            a, j = 0.0, i
                            for _ in range(R):
                                X = mul(X, at(U, j, m))
                                a += A[j, m]
                                j = up[j, m]
                            for _ in range(Q):
                                X = mul(X, at(U, j, n))
                                a += A[j, n]
                                j = up[j, n]
                            j = i
                            for _ in range(Q):
                                Y = mul(Y, at(U, j, n))
                                a -= A[j, n]
                                j = up[j, n]
                            for _ in range(R):
                                Y = mul(Y, at(U, j, m))
                                a -= A[j, m]
                                j = up[j, m]
                            out[s // every, 0, w] += np.cos(2 * a)
                            out[s // every, 1, w] += np.cos(a) * mul(X, dag(Y))[0]
            out[s // every] /= 6 * V
    return out


def turns():
    rows = []
    for N in range(2, 9):
        colour = int(np.ceil(11 * N / 4) - 1)  # most families for which colour still hides at a distance
        weak = int(np.ceil(21.5 / (N + 1)) - 1)
        rows.append(dict(colours=N, weak_doublets_even=(N + 1) % 2 == 0, matter_lump_is_matter=N % 2 == 1, most_families=min(colour, weak), three_fit=min(colour, weak) >= 3, same_screening=N + 1 == 4))
    return rows


if __name__ == "__main__":
    if sys.argv[1] == "turns":
        r = turns()
        [print(x) for x in r]
        json.dump(r, open("../data/toe_pass13163_turns.json", "w"), indent=1)
        sys.exit()
    from toe_pass13163_light import chi

    L, sweeps, seed = map(int, sys.argv[1:4])
    rows = []
    for b in map(float, sys.argv[4:]):
        t0 = time.time()
        W = run(L, b, sweeps, sweeps // 4, seed, 5)
        k = np.array_split(W, 8)
        row = dict(strength=b)
        for c, name in enumerate(("number", "whole")):
            g = lambda w: chi(-np.log(np.maximum(w[c], 1e-12)))
            J = np.array([g(np.concatenate(k[:i] + k[i + 1 :]).mean(0)) for i in range(8)])
            x = g(W.mean(0))
            row[name] = dict(chi=x.tolist(), ratio=float(x[1] / x[0]), err=float((J[:, 1] / J[:, 0]).std() * np.sqrt(7)), plaquette=float(W[:, c, 0].mean()))
        rows.append(row)
        print(b, {n: [round(row[n][z], 3) for z in ("ratio", "err", "plaquette")] for n in ("number", "whole")}, round(time.time() - t0), flush=True)
        json.dump(rows, open(f"../data/toe_pass13163_both_{L}_{seed}.json", "w"))
