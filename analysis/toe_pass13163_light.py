"""Pass 13163d: price lists WITH time, and the strength of free light.
The other line showed (L1597) that a price from still noise need not be an energy.  Here time is a direction of the world: every plaquette of a 4d world carries a whole number n of flow with price t|n|^p; done over all n this is the weight F_p(angle) = sum_n exp(-t|n|^p + i n angle).  Loops then give true energies.
Strength of light far away: string number chi(3,3) / (same number of a world of free light with strength 1) = e^2 ; alpha = e^2 / 4 pi.
usage: light.py L SWEEPS SEED p t1 t2 ...    (p = 0: cos weight, t = its strength)"""
import json
import sys
import time

import numpy as np
from numba import njit
from toe_pass13162_colour import table

M = 4096


def weight(p, t):
    a = 2 * np.pi * np.arange(M) / M
    if p == 0:
        return t * np.cos(a)
    n = np.arange(1, 400)
    F = 1 + 2 * (np.exp(-t * n[:, None] ** p) * np.cos(n[:, None] * a)).sum(0)
    assert F.min() > 0, "negative weight"
    return np.log(F)


@njit(cache=True)
def run(L, S, sweeps, warm, seed, every):
    np.random.seed(seed)
    up, dn = table(L)
    V = L**4
    A = np.zeros((V, 4))
    tp = 2 * np.pi
    f = lambda x: S[int((x % tp) / tp * M + 0.5) % M]
    out = np.zeros((sweeps // every, 5))
    size = 1.0
    for s in range(-warm, sweeps):
        ok = 0
        for i in range(V):
            for m in range(4):
                b = np.zeros(6)
                k = 0
                for n in range(4):
                    if n != m:
                        b[k] = A[up[i, m], n] - A[up[i, n], m] - A[i, n]
                        j = dn[i, n]
                        b[k + 1] = -A[up[j, m], n] - A[j, m] + A[j, n]
                        k += 2
                old = 0.0
                for q in range(6):
                    old += f(A[i, m] + b[q])
                for _ in range(3):
                    x = A[i, m] + size * (np.random.random() - 0.5) * 2
                    new = 0.0
                    for q in range(6):
                        new += f(x + b[q])
                    if np.random.random() < np.exp(new - old):
                        A[i, m] = x % tp
                        old = new
                        ok += 1
        if s < 0:
            size = min(np.pi, size * (1.05 if ok > 1.5 * 4 * V else 0.95))
        elif s % every == 0:
            c = 0
            for i in range(V):
                for m in range(4):
                    for n in range(4):
                        if n == m:
                            continue
                        c += 1
                        for w, (R, T) in enumerate(((1, 1), (1, 2), (2, 2), (2, 3), (3, 3))):
                            a, j = 0.0, i
                            for _ in range(R):
                                a += A[j, m]
                                j = up[j, m]
                            for _ in range(T):
                                a += A[j, n]
                                j = up[j, n]
                            j = i
                            for _ in range(T):
                                a -= A[j, n]
                                j = up[j, n]
                            for _ in range(R):
                                a -= A[j, m]
                                j = up[j, m]
                            out[s // every, w] += np.cos(a)
            out[s // every] /= c
    return out


def free(L):
    """-ln W / e^2 for free light on the same grid (loops in a plane)"""
    k = 2 * np.pi * np.fft.fftfreq(L)
    K = np.array(np.meshgrid(k, k, k, k, indexing="ij"))
    h = (4 * np.sin(K / 2) ** 2).sum(0)
    h[0, 0, 0, 0] = 1
    r = []
    for R, T in ((1, 1), (1, 2), (2, 2), (2, 3), (3, 3)):
        s = lambda x, n: np.where(abs(np.sin(x / 2)) < 1e-12, float(n), np.sin(n * x / 2) / np.where(abs(np.sin(x / 2)) < 1e-12, 1, np.sin(x / 2)))
        J = (s(K[0], R) * s(K[1], T)) ** 2 * 4 * (np.sin(K[0] / 2) ** 2 + np.sin(K[1] / 2) ** 2) / h
        J[0, 0, 0, 0] = 0
        r.append(J.sum() / L**4 / 2)
    return np.array(r)


chi = lambda w: np.array([w[2] + w[0] - 2 * w[1], w[4] + w[2] - 2 * w[3]])  # from -ln W

if __name__ == "__main__":
    L, sweeps, seed, p = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    c = chi(free(L))
    rows = []
    for t in map(float, sys.argv[5:]):
        t0 = time.time()
        W = run(L, weight(p, t), sweeps, sweeps // 4, seed, 5)
        g = lambda w: chi(-np.log(np.maximum(w, 1e-12)))
        k = np.array_split(W, 8)
        J = np.array([g(np.concatenate(k[:i] + k[i + 1 :]).mean(0)) for i in range(8)])
        x, e = g(W.mean(0)), J.std(0) * np.sqrt(7)
        rows.append(dict(p=p, t=t, plaquette=float(W[:, 0].mean()), chi=x.tolist(), err=e.tolist(), ratio=float(x[1] / x[0]), free_ratio=float(c[1] / c[0]), alpha=float(x[1] / c[1] / 4 / np.pi), alpha_err=float(e[1] / c[1] / 4 / np.pi)))
        print({a: np.round(b, 4) for a, b in rows[-1].items()}, round(time.time() - t0), flush=True)
        json.dump(rows, open(f"../data/toe_pass13163_light_{L}_{p:g}_{seed}.json", "w"))
