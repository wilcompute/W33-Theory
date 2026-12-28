"""Pass 13118c: a task ladder without a top.  What stops progress?
Law and arithmetic of 13117 (reversible).  The n-th target is the answer after n steps of one long random recipe, so the
ladder has as many rungs as the genome can hold.  Food is relative: the chance of a blank partner is the share of 8 copiers
drawn from the soup whose level is lower, equal levels counting half (nothing for level 0).  (First version: equal levels counted
nothing; once all were equally good skill earned nothing and was lost again.)  Prediction to test: progress ends where copying errors cost as much as a rung earns,
so the final level should rise when the mutation rate falls, and stop at the memory limit otherwise."""
import json, sys, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13117_race import path


def recipe(n, seed, smooth=False):
    """smooth: only instructions that change the answer at once, so every rung is one new instruction"""
    r = np.random.default_rng(seed); g = [11]
    while len(g) < n: g.append(int(r.choice([11, 12, 13] if smooth else [11, 12, 13, 14, 15])))
    o = np.zeros(n, np.int64); k = path(np.array(g), o); return np.array(g), o[:k]


def gaps(g):
    """number of new instructions needed for each rung"""
    o = np.zeros(len(g), np.int64); n = [path(g[:i], o) for i in range(len(g) + 1)]; first = [n.index(k) for k in range(max(n) + 1)]; return [b - a for a, b in zip(first, first[1:])]


@njit(cache=True)
def lev(g, T, buf):
    n = path(g, buf)
    if n == 0: return 0
    for i in range(len(T)):
        if T[i] == buf[n - 1]: return i + 1
    return 0


@njit(cache=True)
def world(S, T, mode, yoke, mut, isl, epochs, seed):
    np.random.seed(seed); N, L = S.shape; buf = np.zeros(L, np.int64); l = np.array([lev(S[i], T, buf) for i in range(N)]); cop = np.array([(S[i] == 9).sum() & 1 for i in range(N)]); qs = np.zeros(epochs); m = N // isl
    for e in range(epochs):
        tot = 0
        for g in range(isl):
            p = np.random.permutation(m) + g * m
            for k in range(m // 2):
                a, b = p[2 * k], p[2 * k + 1]; win = False
                if mode:
                    if l[a] > 0:
                        x = 0.; seen = 0
                        for _ in range(60):
                            o = g * m + np.random.randint(m)
                            if cop[o]: seen += 1; x += 1. if l[a] > l[o] else (.5 if l[a] == l[o] else 0.)
                            if seen == 8: break
                        win = np.random.random() < x / max(seen, 1)
                else: win = np.random.random() < yoke[e]
                if win: S[b] = 0; cop[b] = 0; l[b] = 0; tot += 1
                c = 0
                for o in S[a]: c += o == 9
                if c & 1: S[b] ^= S[a]; l[b] = lev(S[b], T, buf); cop[b] = (S[b] == 9).sum() & 1
        qs[e] = tot / (N / 2)
        for _ in range(np.random.poisson(.3 * N)): i = np.random.randint(N); S[i] = 0; l[i] = 0; cop[i] = 0
        for _ in range(np.random.poisson(mut * N * L)): i = np.random.randint(N); S[i, np.random.randint(L)] = np.random.randint(16); l[i] = lev(S[i], T, buf); cop[i] = (S[i] == 9).sum() & 1
        if isl > 1:
            for _ in range(np.random.poisson(.001 * N)): i, j = np.random.randint(N), np.random.randint(N); x = S[i].copy(); S[i] = S[j]; S[j] = x; y = l[i]; l[i] = l[j]; l[j] = y; y = cop[i]; cop[i] = cop[j]; cop[j] = y
    return qs


def one(j):
    L, mut, isl, seed, epochs, N, smooth = j; g, T = recipe(L - 1, 100 + seed, smooth); out = dict(L=L, mutation=mut, islands=isl, seed=seed, rungs=len(T), smooth=smooth, gaps=gaps(g)); yoke = np.zeros(epochs); E = epochs // 20; buf = np.zeros(L, np.int64)
    for mode in (True, False):
        S = np.zeros((N, L), np.int64); S[:N // 20, 0] = 9; H = []; qs = []
        for b in range(20):
            qs.append(world(S, T, mode, yoke[b * E:(b + 1) * E], mut, isl, E, seed * 100 + b)); C = S[((S == 9).sum(1) & 1) == 1]; v = np.array([lev(x, T, buf) for x in C]) if len(C) else np.zeros(1); H.append([float(len(C) / N), float(v.mean()), int(np.percentile(v, 90)), int(v.max())])
        if mode: yoke = np.concatenate(qs)
        out["ladder" if mode else "control"] = H
    return out


if __name__ == "__main__":
    ep = int(sys.argv[1]) if len(sys.argv) > 1 else 4000; J = [(64, m, 1, s, ep, 4096, sm) for sm in (False, True) for m in (1e-4, 3e-4, 1e-3, 3e-3) for s in (1, 2, 3)] + [(64, 3e-4, 8, s, ep, 4096, False) for s in (1, 2, 3)] + [(16, 3e-4, 1, s, ep, 4096, False) for s in (1, 2, 3)]
    if len(sys.argv) > 2:                                # long runs: slow or stopped?
        with Pool(6) as p: R = p.map(one, [(64, m, 1, s, 12000, 4096, True) for m in (1e-4, 3e-4) for s in (1, 2, 3)], chunksize=1)
        json.dump(R, open("data/toe_pass13118_ladder_long.json", "w"), indent=1); [print(r["mutation"], r["seed"], "mean", [round(h[1], 1) for h in r["ladder"][::2]], "best tenth", [h[2] for h in r["ladder"][::2]], "control", r["control"][-1]) for r in R]; sys.exit()
    with Pool(8) as p: R = p.map(one, J, chunksize=1)
    json.dump(dict(epochs=ep, runs=R), open("data/toe_pass13118_ladder.json", "w"), indent=1)
    for r in R: print("smooth" if r["smooth"] else "gaps", r["gaps"][:16], r["L"], r["mutation"], r["islands"], r["seed"], "rungs", r["rungs"], "mean", [round(h[1], 1) for h in r["ladder"][::3]], "top10% max", r["ladder"][-1][2:], "copiers", round(r["ladder"][-1][0], 2), "control", round(r["control"][-1][1], 2), r["control"][-1][3])
