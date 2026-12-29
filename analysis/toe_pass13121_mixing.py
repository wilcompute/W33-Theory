"""Pass 13121c: why did mixing fail?  Programs of eight parts (13120b).  Four ways to mix, each at the same rate:
 exchange, any partner (13120b) | exchange, partner of equal level | child of two: while a writes itself onto a blank place one part of the text comes from
 a third copier c, parents stay whole | the same with c of level >= that of a | control: the WHOLE text comes from that better c (choice without mixing).   Also measured: does exchange change the spread of levels?"""
import json, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13118_ladder import recipe
from toe_pass13120_modules import tot


@njit(cache=True)
def world(S, T, n, mut, mode, rate, epochs, seed):
    np.random.seed(seed); N, L = S.shape; buf = np.zeros(L, np.int64); l = np.array([tot(S[i], T, n, buf) for i in range(N)]); cop = np.array([(S[i] == 9).sum() & 1 for i in range(N)]); sp = np.zeros(4)
    for e in range(epochs):
        p = np.random.permutation(N); births = 0; nc = 0
        for q in range(N // 2):
            a, b = p[2 * q], p[2 * q + 1]
            if l[a] > 0:
                x = 0.; seen = 0
                for _ in range(60):
                    o = np.random.randint(N)
                    if cop[o]: seen += 1; x += 1. if l[a] > l[o] else (.5 if l[a] == l[o] else 0.)
                    if seen == 8: break
                if np.random.random() < x / max(seen, 1): S[b] = 0; cop[b] = 0; l[b] = 0
            if cop[a]:
                empty = S[b].sum() == 0
                S[b] ^= S[a]
                if mode >= 3 and empty and np.random.random() < rate:
                    for _ in range(100):
                        c = np.random.randint(N)
                        if c != b and c != a and cop[c] and (mode == 3 or l[c] >= l[a]):
                            u = 8 * np.random.randint(8); k9 = 0
                            for i in range(u, u + 8): k9 += (S[a, i] == 9) + (S[c, i] == 9)
                            if not k9 & 1 or mode == 5:
                                for i in range(0 if mode == 5 else u, L if mode == 5 else u + 8): S[b, i] ^= S[a, i] ^ S[c, i]
                            break
                l[b] = tot(S[b], T, n, buf); cop[b] = (S[b] == 9).sum() & 1
        for _ in range(np.random.poisson(.3 * N)): i = np.random.randint(N); S[i] = 0; l[i] = 0; cop[i] = 0
        for _ in range(np.random.poisson(mut * N * L)): i = np.random.randint(N); S[i, np.random.randint(L)] = np.random.randint(16); l[i] = tot(S[i], T, n, buf); cop[i] = (S[i] == 9).sum() & 1
        if mode in (1, 2):
            v0 = l[cop == 1].astype(np.float64)
            for _ in range(np.random.poisson(rate * N * .25)):
                i = np.random.randint(N)
                if not cop[i]: continue
                for _ in range(200):
                    j = np.random.randint(N)
                    if j != i and cop[j] and (mode == 1 or l[j] == l[i]): break
                else: continue
                u = 8 * np.random.randint(8); k9 = 0
                for c in range(u, u + 8): k9 += (S[i, c] == 9) + (S[j, c] == 9)
                if k9 & 1: continue
                for c in range(u, u + 8): y = S[i, c]; S[i, c] = S[j, c]; S[j, c] = y
                l[i] = tot(S[i], T, n, buf); l[j] = tot(S[j], T, n, buf)
            v1 = l[cop == 1].astype(np.float64); sp += np.array([v0.mean(), v1.mean(), v0.var(), v1.var()]) / epochs
    return sp


NAMES = ("none", "exchange, any partner", "exchange, equal partner", "child of two, any", "child of two, better", "whole copy of the better")


def one(j):
    mode, rate, mut, seed = j; N = 4096; R = [recipe(7, 1000 * seed + m, True)[1] for m in range(8)]; T = np.zeros((8, 8), np.int64); n = np.array([len(r) for r in R])
    for m, r in enumerate(R): T[m, :len(r)] = r
    S = np.zeros((N, 64), np.int64); S[:N // 20, 0] = 9; H = []; sp = []
    for b in range(20): sp.append(world(S, T, n, mut, mode, rate, 100, seed * 100 + b)); C = S[((S == 9).sum(1) & 1) == 1]; v = np.array([tot(x, T, n, np.zeros(64, np.int64)) for x in C]); H.append([len(C) / N, float(v.mean()), int(np.percentile(v, 90)), int(v.max())])
    return dict(name=NAMES[mode], rate=rate, mutation=mut, seed=seed, history=H, mean_and_spread_before_after=np.mean(sp[5:], 0).tolist())


if __name__ == "__main__":
    J = [(m, r, mu, s) for mu in (3e-4, 1e-3) for m, r in ((0, 0.), (1, .3), (2, .3), (3, .3), (4, .3), (3, 1.), (4, 1.), (5, .3), (5, 1.)) for s in (1, 2, 3, 4)]
    with Pool(6) as p: R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13121_mixing.json", "w"), indent=1)
    for i in range(0, len(R), 4): q = R[i:i + 4]; print(q[0]["mutation"], q[0]["name"], q[0]["rate"], "early", [round(r["history"][4][1], 1) for r in q], "late", [round(float(np.mean([h[1] for h in r["history"][15:]])), 1) for r in q], "best tenth", [r["history"][-1][2] for r in q], "mean,var before/after", np.round(np.mean([r["mean_and_spread_before_after"] for r in q], 0), 2))
