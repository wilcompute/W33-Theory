"""Pass 13164d: matter on the links.   The world of light of 13163d (textbook weight t cos) plus charged matter that hops from place to place: each link gets the extra weight k cos(angle)  (matter field turned away, charge 1).
Does matter move the border between tied and free, and does it move the CEILING of the strength of light?
usage: matter.py L SWEEPS SEED k t1 t2 ..."""
import json
import sys
import time

import numpy as np
from numba import njit
from toe_pass13162_colour import table
from toe_pass13163_light import chi, free


@njit(cache=True)
def run(L, t, h, sweeps, warm, seed, every):
    np.random.seed(seed)
    up, dn = table(L)
    V = L**4
    A = np.zeros((V, 4))
    tp = 2 * np.pi
    out = np.zeros((sweeps // every, 6))
    size = 1.0
    for s in range(-warm, sweeps):
        ok = 0
        for i in range(V):
            for m in range(4):
                x, y = h, 0.0
                for n in range(4):
                    if n != m:
                        j = dn[i, n]
                        for b in (A[up[i, m], n] - A[up[i, n], m] - A[i, n], -A[up[j, m], n] - A[j, m] + A[j, n]):
                            x += t * np.cos(b)
                            y -= t * np.sin(b)
                r, z = np.hypot(x, y), np.arctan2(y, x)
                A[i, m] = 2 * z - A[i, m] if s % 2 else A[i, m]  # free flip, costs nothing
                for _ in range(2):
                    q = A[i, m] + size * (2 * np.random.random() - 1)
                    if np.random.random() < np.exp(r * (np.cos(q - z) - np.cos(A[i, m] - z))):
                        A[i, m] = q % tp
                        ok += 1
        if s < 0:
            size = min(np.pi, size * (1.05 if ok > 4 * V else 0.95))
        elif s % every == 0:
            for i in range(V):
                for m in range(4):
                    out[s // every, 5] += np.cos(A[i, m]) * 3
                    for n in range(4):
                        if n == m:
                            continue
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
            out[s // every] /= 12 * V
    return out


if __name__ == "__main__":
    L, sweeps, seed, h = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    c = chi(free(L))
    rows = []
    for t in map(float, sys.argv[5:]):
        t0 = time.time()
        W = run(L, t, h, sweeps, sweeps // 4, seed, 5)
        g = lambda w: chi(-np.log(np.maximum(w[:5], 1e-12)))
        k = np.array_split(W, 8)
        J = np.array([g(np.concatenate(k[:i] + k[i + 1 :]).mean(0)) for i in range(8)])
        x, e = g(W.mean(0)), J.std(0) * np.sqrt(7)
        rows.append(dict(matter=h, t=t, plaquette=float(W[:, 0].mean()), hop=float(W[:, 5].mean()), ratio=float(x[1] / x[0]), ratio_err=float((J[:, 1] / J[:, 0]).std() * np.sqrt(7)), free_ratio=float(c[1] / c[0]), alpha=float(x[1] / c[1] / 4 / np.pi), alpha_err=float(e[1] / c[1] / 4 / np.pi)))
        print({a: float(np.round(b, 4)) for a, b in rows[-1].items()}, round(time.time() - t0), flush=True)
        json.dump(rows, open(f"../data/toe_pass13164_matter_{L}_{h:g}_{seed}.json", "w"), indent=1)
