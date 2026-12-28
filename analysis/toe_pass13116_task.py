"""Pass 13116e: reversible soup of Pass 13115, now with a task.  Food = a blank partner.

Instructions 11..15 act on three small numbers (r0=x, r1=y, r2=0), once per run, in the order of the genome:
 11 r2+=r0   12 r2+=r1   13 r2^=r0   14 r0+=r1   15 r1+=r0      (mod 16, each reversible)
Before a program acts on its partner, the partner is blanked with chance q.  Task world: q depends on the hardest
target its answer r2 meets for every (x,y): x | x+y | 2x+y | (2x+y)^x | 3(x+y)... (list T, chances Q).
Start: 5% plain copiers (genome 9000...) and 5% random programs in blank memory.
Background: 30% of the places are blanked at random each epoch (without it plain copiers die out: first version).
Skill is counted among working copiers only; scrambled programs hit easy targets by luck (22%).
Control world (yoked): every program has the average q of the matching task world, epoch by epoch.
"""
import json, sys, numpy as np
from numba import njit
from toe_pass13115_soup import L, W, ANC, run, census, fertile
Q = np.array([0.0, 0.10, 0.25, 0.45, 0.70, 1.0]); BG = 0.3


@njit(cache=True)
def answer(g, x, y):
    a, b, r = x, y, 0
    for o in g:
        if o == 11: r = (r + a) % 16
        elif o == 12: r = (r + b) % 16
        elif o == 13: r ^= a
        elif o == 14: a = (a + b) % 16
        elif o == 15: b = (b + a) % 16
    return r


@njit(cache=True)
def level(g):
    ok = np.ones(6, np.bool_); ok[0] = False
    for x in range(16):
        for y in range(16):
            r = answer(g, x, y); T = (x, (x + y) % 16, (2 * x + y) % 16, ((2 * x + y) % 16) ^ x, 0)
            for k in range(4):
                if r != T[k]: ok[k + 1] = False
            if r != ((((3 * x + 2 * y) % 16) ^ x)): ok[5] = False
        if not ok.any(): return 0
    b = 0
    for k in range(6):
        if ok[k]: b = k
    return b


@njit(cache=True)
def world(S, H, rev, task, yoke, mut, epochs, seed):
    np.random.seed(seed); N = len(S); t = np.zeros(W, np.int64); h = np.zeros(2, np.int64); qs = np.zeros(epochs); hist = np.zeros((epochs, 6)); lev = np.array([level(S[i]) for i in range(N)])
    for e in range(epochs):
        p = np.random.permutation(N); tot = 0.
        for k in range(N // 2):
            a, b = p[2 * k], p[2 * k + 1]; q = Q[lev[a]] if task else yoke[e]; tot += q
            if np.random.random() < q: S[b] = 0; H[b] = 0
            t[:L] = S[a]; t[L:] = S[b]; h[0] = H[a]; h[1] = (H[b] + L) % W
            run(t, h, rev); S[a] = t[:L]; S[b] = t[L:]; H[a] = h[0]; H[b] = (h[1] - L) % W; lev[a] = level(S[a]); lev[b] = level(S[b])
        qs[e] = tot / (N // 2)
        for _ in range(np.random.poisson(BG * N)): i = np.random.randint(N); S[i] = 0; H[i] = 0; lev[i] = 0
        for _ in range(np.random.poisson(mut * N * L)): i = np.random.randint(N); S[i, np.random.randint(L)] = np.random.randint(16); lev[i] = level(S[i])
        for i in range(N): hist[e, lev[i]] += 1. / N
    return qs, hist


def copiers(S, rev):
    n = np.zeros(6); c = {}
    for g in S[(S == 9).any(1) | (S == 10).any(1)]: c[g.tobytes()] = c.get(g.tobytes(), 0) + 1
    for k, m in c.items():
        g = np.frombuffer(k, np.int64).copy()
        if fertile(g, rev): n[level(g)] += m
    return n


def one(j):
    rev, seed, epochs, N, mut = j; out = {}; yoke = np.zeros(epochs)
    for task in (True, False):
        rng = np.random.default_rng(seed); S = np.zeros((N, L), np.int64); S[:N // 20] = ANC; S[N // 20:N // 10] = rng.integers(0, 16, (N // 10 - N // 20, L)); H = np.zeros(N, np.int64); parts = []; cop = []
        for b in range(10):
            z = slice(b * (epochs // 10), (b + 1) * (epochs // 10)); parts.append(world(S, H, rev, task, yoke[z], mut, epochs // 10, seed * 100 + b)); cop.append(copiers(S, rev))
        qs = np.concatenate([a for a, _ in parts]); hist = np.concatenate([a for _, a in parts]); yoke = qs if task else yoke; cop = np.array(cop); c = census(S, rev)
        first = [int(np.argmax(hist[:, k:].sum(1) > 0.05)) if (hist[:, k:].sum(1) > 0.05).any() else None for k in range(1, 6)]
        d = None
        if task and c["winner"]:
            w = np.array([int(x, 16) for x in c["winner"][0]]); d = [0, 0]
            for s in range(6):
                Z = np.zeros((N, L), np.int64); K = np.zeros(N, np.int64); Z[:N // 20] = w; Z[N // 20:N // 10] = ANC; world(Z, K, rev, True, yoke, 0., 40, s); d[0] += int((Z == w).all(1).sum()); d[1] += int((Z == ANC).all(1).sum())
        out["task" if task else "control"] = dict(copiers_by_level_last_half=cop[5:].sum(0).astype(int).tolist(), copier_mean_level=(cop @ np.arange(6) / np.maximum(cop.sum(1), 1)).round(2).tolist(), final_levels=[round(float(x), 3) for x in hist[-50:].mean(0)], epoch_when_level_reached_5pct=first, mean_blank_supply=float(qs[-50:].mean()), winner=c["winner"], winner_level=int(level(np.array([int(x, 16) for x in c["winner"][0]]))) if c["winner"] else None, replicators=c["replicators"], mean_symbols=c["mean_symbols"], duel_winner_vs_ancestor=d)
    return dict(reversible=rev, seed=seed, mutation=mut, **out)


if __name__ == "__main__":
    from multiprocessing import Pool
    ep = int(sys.argv[1]) if len(sys.argv) > 1 else 1000; J = [(True, s, ep, 4096, 1e-3) for s in range(1, 6)] + [(False, s, ep, 4096, 1e-3) for s in (1, 2, 3)]
    with Pool(8) as p: R = p.map(one, J, chunksize=1)
    json.dump(dict(targets=["none", "x", "x+y", "2x+y", "(2x+y)^x", "(3x+2y)^x"], reward_chance=Q.tolist(), background=BG, epochs=ep, runs=R), open("data/toe_pass13116_task.json", "w"), indent=1, default=int)
    for r in R:
        for k in ("task", "control"): print(r["reversible"], r["seed"], r["mutation"], k, *r[k].values(), flush=True)
