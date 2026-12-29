"""Pass 13137b2: the spin step in 3+1 from whole counts only.  The wave F = R8 (four plain waves in a row) is in 3+1 simply
N/(64 pi^2 rho): the number of events between.  Its spin step is x-slash * 2 F'(sigma), F' = 4 N (dF/dN)/(2 sigma).
Law to test: two spin steps on F = the plain wave law applied to it, R14 = sigma^5/(2^13 pi 6! 5!).
Own time from counts without small-number bias: sqrt(V) -> N!/Gamma(N+1/2), V -> N.  Averaged over independent worlds.
control 'no arrow': the same sum without the directions (z.(x-z) replaced by its largest value, sqrt(s1 s2))."""
import json
import sys
from multiprocessing import Pool

import numpy as np
from scipy.special import gammaln
from toe_pass13137_dirac4 import sprinkle

B = ((0.3, 0.4), (0.45, 0.55), (0.6, 0.75))
V = ((0, 0.3), (0.3, 0.5), (0.5, 0.7))


def one(j):
    M, seed = j
    P = sprinkle(M, np.random.default_rng([M, seed, 7]))
    d = P[None] - P[:, None]
    r2 = (d[..., 1:] ** 2).sum(-1)
    s = d[..., 0] ** 2 - r2
    C = np.triu(s > 0, 1).astype(np.float32)
    rho = M * 24 / np.pi
    N = np.rint(C @ C).astype(np.float64) * C
    c = np.sqrt(24 / (np.pi * rho))  # sigma = c sqrt(V)
    g = np.exp(gammaln(N + 1) - gammaln(N + 0.5)) * C  # direct links count too: weight 1/sqrt(pi)
    k = 2 / (64 * np.pi**2 * rho * c)  # F' = 2 N (dF/dN)/sigma = k sqrt(V)
    a, b = (k * g).astype(np.float32), (k * c * N).astype(np.float32)
    L = 2 / rho * (c * g * (a @ a) - b @ a - a @ b)
    q = (np.sqrt(np.maximum(s, 0)) * a * C).astype(np.float32)
    W = 4 / rho * (q @ q)
    ex = np.where(C > 0, s, 0) ** 5 / (2**13 * np.pi * 86400)
    v = np.sqrt(r2) / np.where(d[..., 0] > 0, d[..., 0], 1)
    t = np.sqrt(np.maximum(s, 0)) * C
    out = []
    for lo, hi in B:
        u = (t > lo) & (t < hi)
        out.append([[float(L[u & w].sum()), float(W[u & w].sum()), float(ex[u & w].sum())] for w in ((v >= x) & (v < y) for x, y in V)])
    return M, out


if __name__ == "__main__":
    J = [(M, s) for M, n in ((750, 24), (1500, 12), (3000, 6)) for s in range(n)]
    with Pool(2) as p:
        R = p.map(one, J, chunksize=1)
    res = []
    for M in (750, 1500, 3000):
        A = np.array([x for m, x in R if m == M])  # worlds, own time, speed, (L, W, exact)
        S = A.sum(0)
        tot = A.sum(2)
        ratio = tot.sum(0)[:, 0] / tot.sum(0)[:, 2]
        err = (tot[..., 0] / tot[..., 2]).std(0) / np.sqrt(len(A) - 1)
        with np.errstate(all="ignore"):
            sp = S[..., 0] / S[..., 2]
        res.append(dict(M=M, worlds=len(A), ratio=ratio.tolist(), err=err.tolist(), by_speed=np.nan_to_num(sp).tolist(), no_arrow=(tot.sum(0)[:, 1] / tot.sum(0)[:, 2]).tolist()))
        print(M, "two steps / exact at own time", B, np.round(ratio, 3), "+-", np.round(err, 3), "by speed", np.round(sp, 3).tolist(), "no arrow", np.round(res[-1]["no_arrow"], 2), flush=True)
    json.dump(res, open("../data/toe_pass13137_step4.json", "w"), indent=1)
