"""Pass 13120b: does mixing pay when programs are built from separate parts?
Genome 64 = 8 parts of 8 symbols; each part has its own short recipe, its level is the number of rungs it solves; the level of a program
is the sum.  Food, copying and mutation as in 13119a.  Mixing: none / exchange of whole parts / exchange of arbitrary stretches."""
import json, sys, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13118_ladder import recipe, lev


@njit(cache=True)
def tot(g, T, n, buf):
    s = 0
    for m in range(8): s += lev(g[8 * m:8 * m + 8], T[m, :n[m]], buf)
    return s


@njit(cache=True)
def world(S, T, n, mut, mix, whole, epochs, seed):
    np.random.seed(seed); N, L = S.shape; buf = np.zeros(L, np.int64); l = np.array([tot(S[i], T, n, buf) for i in range(N)]); cop = np.array([(S[i] == 9).sum() & 1 for i in range(N)])
    for e in range(epochs):
        p = np.random.permutation(N)
        for q in range(N // 2):
            a, b = p[2 * q], p[2 * q + 1]
            if l[a] > 0:
                x = 0.; seen = 0
                for _ in range(60):
                    o = np.random.randint(N)
                    if cop[o]: seen += 1; x += 1. if l[a] > l[o] else (.5 if l[a] == l[o] else 0.)
                    if seen == 8: break
                if np.random.random() < x / max(seen, 1): S[b] = 0; cop[b] = 0; l[b] = 0
            if cop[a]: S[b] ^= S[a]; l[b] = tot(S[b], T, n, buf); cop[b] = (S[b] == 9).sum() & 1
        for _ in range(np.random.poisson(.3 * N)): i = np.random.randint(N); S[i] = 0; l[i] = 0; cop[i] = 0
        for _ in range(np.random.poisson(mut * N * L)): i = np.random.randint(N); S[i, np.random.randint(L)] = np.random.randint(16); l[i] = tot(S[i], T, n, buf); cop[i] = (S[i] == 9).sum() & 1
        for _ in range(np.random.poisson(mix * N)):
            i, j = np.random.randint(N), np.random.randint(N)
            if i == j or not (cop[i] and cop[j]): continue
            if whole: u = 8 * np.random.randint(8); v = u + 7
            else:
                u, v = np.random.randint(L), np.random.randint(L)
                if u > v: u, v = v, u
            n9 = 0
            for c in range(u, v + 1): n9 += (S[i, c] == 9) + (S[j, c] == 9)
            if n9 & 1: continue
            for c in range(u, v + 1): y = S[i, c]; S[i, c] = S[j, c]; S[j, c] = y
            l[i] = tot(S[i], T, n, buf); l[j] = tot(S[j], T, n, buf)


def one(j):
    name, mut, mix, whole, seed = j; N = 4096; R = [recipe(7, 1000 * seed + m, True)[1] for m in range(8)]; T = np.zeros((8, 8), np.int64); n = np.array([len(r) for r in R])
    for m, r in enumerate(R): T[m, :len(r)] = r
    S = np.zeros((N, 64), np.int64); S[:N // 20, 0] = 9; H = []
    for b in range(20): world(S, T, n, mut, mix, whole, 100, seed * 100 + b); C = S[((S == 9).sum(1) & 1) == 1]; v = np.array([tot(x, T, n, np.zeros(64, np.int64)) for x in C]); H.append([len(C) / N, float(v.mean()), int(np.percentile(v, 90)), int(v.max())])
    return dict(name=name, mutation=mut, seed=seed, top=int(n.sum()), history=H)


if __name__ == "__main__":
    J = [(nm, m, x, w, s) for m in (3e-4, 1e-3, 3e-3) for nm, x, w in (("none", 0., True), ("whole parts", .3, True), ("any stretch", .3, False)) for s in (1, 2, 3, 4)] + [("whole parts, rate %g" % x, 1e-3, x, True, s) for x in (.003, .01, .03, .1) for s in (1, 2, 3, 4)]
    if "rates" in sys.argv: J = J[36:]                         # only the scan of mixing rates; keeps the rest of the file
    with Pool(4) as p: R = p.map(one, J, chunksize=1)
    F = "data/toe_pass13120_modules.json"; R = (json.load(open(F))[:36] if "rates" in sys.argv else []) + R; json.dump(R, open(F, "w"), indent=1)
    for i in range(0, len(R), 4): q = R[i:i + 4]; print(q[0]["mutation"], q[0]["name"], "early", [round(r["history"][4][1], 1) for r in q], "late", [round(float(np.mean([h[1] for h in r["history"][15:]])), 1) for r in q], "copiers", [round(r["history"][-1][0], 2) for r in q])
