"""Pass 13119a: repair and mixing on the ladder without a top (13118c).
Mixing: two working copiers exchange a segment (kept only if both still copy: an exchange, so reversible).
Repair: symbol 10, idle until now, is a repair gene: k of them lower the error rate of the string that carries them by 2^-k (k<=6).
Nobody switches it on: it must appear by mutation and pay for itself.  cost c: each gene lowers the chance of food by the factor 1-c.
Question: does the population climb higher?  And what does selection do with the error rate?"""
import json, sys, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13118_ladder import recipe, lev


@njit(cache=True)
def world(S, T, mut, mix, rep, cost, epochs, seed):
    np.random.seed(seed); N, L = S.shape; buf = np.zeros(L, np.int64); l = np.zeros(N, np.int64); cop = np.zeros(N, np.int64); k10 = np.zeros(N, np.int64)
    def_ = 0
    for i in range(N): l[i] = lev(S[i], T, buf); cop[i] = (S[i] == 9).sum() & 1; k10[i] = min((S[i] == 10).sum(), 6)
    for e in range(epochs):
        p = np.random.permutation(N)
        for q in range(N // 2):
            a, b = p[2 * q], p[2 * q + 1]; x = 0.; seen = 0
            if l[a] > 0:
                for _ in range(60):
                    o = np.random.randint(N)
                    if cop[o]: seen += 1; x += 1. if l[a] > l[o] else (.5 if l[a] == l[o] else 0.)
                    if seen == 8: break
                if np.random.random() < x / max(seen, 1) * ((1 - cost)**k10[a] if rep else 1.): S[b] = 0; cop[b] = 0; l[b] = 0; k10[b] = 0
            if cop[a]: S[b] ^= S[a]; l[b] = lev(S[b], T, buf); cop[b] = (S[b] == 9).sum() & 1; k10[b] = min((S[b] == 10).sum(), 6)
        for _ in range(np.random.poisson(.3 * N)): i = np.random.randint(N); S[i] = 0; l[i] = 0; cop[i] = 0; k10[i] = 0
        for _ in range(np.random.poisson(mut * N * L)):
            i = np.random.randint(N)
            if rep and np.random.random() > .5**k10[i]: continue
            S[i, np.random.randint(L)] = np.random.randint(16); l[i] = lev(S[i], T, buf); cop[i] = (S[i] == 9).sum() & 1; k10[i] = min((S[i] == 10).sum(), 6)
        for _ in range(np.random.poisson(mix * N)):
            i, j = np.random.randint(N), np.random.randint(N)
            if i == j or not (cop[i] and cop[j]): continue
            u, v = np.random.randint(L), np.random.randint(L)
            if u > v: u, v = v, u
            n9 = 0
            for c in range(u, v + 1): n9 += (S[i, c] == 9) + (S[j, c] == 9)
            if n9 & 1: continue
            for c in range(u, v + 1): y = S[i, c]; S[i, c] = S[j, c]; S[j, c] = y
            for c in (i, j): l[c] = lev(S[c], T, buf); cop[c] = (S[c] == 9).sum() & 1; k10[c] = min((S[c] == 10).sum(), 6)


def one(j):
    name, mut, mix, rep, cost, seed, ep = j; N, L = 4096, 64; g, T = recipe(L - 1, 100 + seed, True); S = np.zeros((N, L), np.int64); S[:N // 20, 0] = 9; H = []
    for b in range(20):
        world(S, T, mut, mix, rep, cost, ep // 20, seed * 100 + b); C = S[((S == 9).sum(1) & 1) == 1]
        if len(C) == 0: H.append([0., 0., 0, 0, 0.]); continue
        v = np.array([lev(x, T, np.zeros(L, np.int64)) for x in C]); H.append([len(C) / N, float(v.mean()), int(np.percentile(v, 90)), int(v.max()), float(np.minimum((C == 10).sum(1), 6).mean())])
    return dict(name=name, mutation=mut, mixing=mix, repair=rep, cost=cost, seed=seed, rungs=len(T), epochs=ep, history=H)


if __name__ == "__main__":
    ep = int(sys.argv[1]); C = (("plain", 0., False, 0.), ("mixing", .3, False, 0.), ("repair", 0., True, 0.), ("repair, costly", 0., True, .03), ("both", .3, True, 0.))
    J = [(n, m, x, r, c, s, ep) for m in (3e-4, 1e-3, 3e-3) for n, x, r, c in C for s in (1, 2, 3, 4)]
    with Pool(6) as p: R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13119_repair.json", "w"), indent=1)
    for m in (3e-4, 1e-3, 3e-3):
        for n, *_ in C: q = [r["history"] for r in R if r["name"] == n and r["mutation"] == m]; print(m, n, "mean", [round(np.mean([h[1] for h in x[15:]]), 1) for x in q], "best tenth", [x[-1][2] for x in q], "genes", [round(x[-1][4], 1) for x in q], "copiers", [round(x[-1][0], 2) for x in q])
