"""Pass 13162d: colour.   Each pair of texts carries a phase (light, U(1)) or a rotation (SU(2), the smallest colour).  All ways of filling a 4d world are summed (Monte Carlo).
String strength = Creutz ratio  chi(2,2) = -ln W22 W11 / W12^2 and chi(3,3) = -ln W33 W22 / W23^2 : price per area left when edge costs are removed.     usage: colour.py u1|su2 L SWEEPS SEED b1 b2 ..."""
import json
import sys
import time

import numpy as np
from numba import njit


@njit(cache=True)
def mul(a, b):
    return (a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3], a[0] * b[1] + a[1] * b[0] + a[2] * b[3] - a[3] * b[2], a[0] * b[2] - a[1] * b[3] + a[2] * b[0] + a[3] * b[1], a[0] * b[3] + a[1] * b[2] - a[2] * b[1] + a[3] * b[0])


@njit(cache=True)
def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


@njit(cache=True)
def dag(a):
    return (a[0], -a[1], -a[2], -a[3])


@njit(cache=True)
def table(L):
    V = L**4
    up = np.zeros((V, 4), np.int64)
    dn = np.zeros((V, 4), np.int64)
    for i in range(V):
        for m in range(4):
            s = L**m
            x = (i // s) % L
            up[i, m] = i + (((x + 1) % L) - x) * s
            dn[i, m] = i + (((x - 1) % L) - x) * s
    return up, dn


@njit(cache=True)
def at(U, i, m):
    return (U[i, m, 0], U[i, m, 1], U[i, m, 2], U[i, m, 3])


@njit(cache=True)
def loop(U, up, i, m, n, R, T):
    A = (1.0, 0.0, 0.0, 0.0)
    B = (1.0, 0.0, 0.0, 0.0)
    j = i
    for _ in range(R):
        A = mul(A, at(U, j, m))
        j = up[j, m]
    for _ in range(T):
        A = mul(A, at(U, j, n))
        j = up[j, n]
    j = i
    for _ in range(T):
        B = mul(B, at(U, j, n))
        j = up[j, n]
    for _ in range(R):
        B = mul(B, at(U, j, m))
        j = up[j, m]
    return mul(A, dag(B))[0]


@njit(cache=True)
def simulate(L, beta, colour, sweeps, warm, seed, every):
    """numbers of light are rotations about one fixed axis (parts 0 and 3)"""
    np.random.seed(seed)
    up, dn = table(L)
    V = L**4
    U = np.zeros((V, 4, 4))
    U[:, :, 0] = 1
    W = np.zeros((sweeps // every, 5))
    size = 0.6
    for s in range(-warm, sweeps):
        ok = 0
        for i in range(V):
            for m in range(4):
                S = (0.0, 0.0, 0.0, 0.0)
                for n in range(4):
                    if n != m:
                        S = add(S, mul(mul(at(U, up[i, m], n), dag(at(U, up[i, n], m))), dag(at(U, i, n))))
                        j = dn[i, n]
                        S = add(S, mul(mul(dag(at(U, up[j, m], n)), dag(at(U, j, m))), at(U, j, n)))
                old = mul(at(U, i, m), S)[0]
                for _ in range(4):
                    if colour:
                        g = (np.random.normal(0, size), np.random.normal(0, size), np.random.normal(0, size))
                    else:
                        g = (0.0, 0.0, np.random.normal(0, size))
                    a = np.sqrt(g[0] ** 2 + g[1] ** 2 + g[2] ** 2) + 1e-300
                    q = (np.cos(a), np.sin(a) * g[0] / a, np.sin(a) * g[1] / a, np.sin(a) * g[2] / a)
                    N = mul(q, at(U, i, m))
                    new = mul(N, S)[0]
                    if np.random.random() < np.exp(beta * (new - old)):
                        for z in range(4):
                            U[i, m, z] = N[z]
                        old = new
                        ok += 1
                U[i, m] /= np.sqrt((U[i, m] ** 2).sum())
        if s < 0:
            size *= 1.05 if ok > 2 * 4 * V else 0.95
        elif s % every == 0:
            k = s // every
            c = 0
            for i in range(V):
                for m in range(4):
                    for n in range(m):
                        W[k, 0] += loop(U, up, i, m, n, 1, 1)
                        W[k, 1] += (loop(U, up, i, m, n, 1, 2) + loop(U, up, i, m, n, 2, 1)) / 2
                        W[k, 2] += loop(U, up, i, m, n, 2, 2)
                        W[k, 3] += (loop(U, up, i, m, n, 2, 3) + loop(U, up, i, m, n, 3, 2)) / 2
                        W[k, 4] += loop(U, up, i, m, n, 3, 3)
                        c += 1
            W[k] /= c
    return W


if __name__ == "__main__":
    kind, L, sweeps, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rows = []
    for b in map(float, sys.argv[5:]):
        t0 = time.time()
        W = simulate(L, b, kind == "su2", sweeps, sweeps // 4, seed, 5)
        f = lambda w: float(-np.log(w[2] * w[0] / w[1] ** 2))
        h = lambda w: float(-np.log(w[4] * w[2] / w[3] ** 2)) if w[4] > 0 else float("nan")
        k = np.array_split(W, 8)
        leave = [np.concatenate(k[:i] + k[i + 1 :]).mean(0) for i in range(8)]
        e = lambda F: float(np.std([F(w) for w in leave]) * np.sqrt(7))
        rows.append(dict(beta=b, plaquette=float(W[:, 0].mean()), string=f(W.mean(0)), error=e(f), string3=h(W.mean(0)), error3=e(h)))
        print(rows[-1], round(time.time() - t0), flush=True)
        json.dump(rows, open(f"../data/toe_pass13162_colour_{kind}_{L}_{seed}.json", "w"))
