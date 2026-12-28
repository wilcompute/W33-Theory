"""Pass 13118b: a closed living world.  Nothing enters or leaves; every step is a permutation of the world's states.
Soup of 13116 (genome copy, five tasks).  Instead of wiping: the place is SWAPPED with the next string of a pantry, which at
the start is all blank.  Mutation: a random number is ADDED to a symbol.  Chance (pairing, mutation) enters only as a random choice of
permutations, so total entropy cannot fall.  Three questions: does life rise and die; how does its span depend on the
pantry; how blank must a beginning be to allow life at all (no pantry, a share f of the soup blank, the rest random)?"""
import json, sys, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13115_soup import L, W, ANC, run, fertile
from toe_pass13116_task import level, Q


def copiers(S):
    """working copiers by level; only strings present at least twice are tested (a lone string is not a lineage)"""
    u, c = np.unique(S[((S == 9) | (S == 10)).any(1)].astype(np.int8), axis=0, return_counts=True); n = np.zeros(6)
    for g, m in zip(u[c > 1], c[c > 1]):
        g = g.astype(np.int64)
        if fertile(g, True): n[level(g)] += m
    return n


@njit(cache=True)
def world(S, H, P, ptr, task, bg, mut, epochs, seed):
    np.random.seed(seed); N = len(S); M = len(P); t = np.zeros(W, np.int64); h = np.zeros(2, np.int64); lev = np.array([level(S[i]) for i in range(N)])
    for e in range(epochs):
        p = np.random.permutation(N)
        for k in range(N // 2):
            a, b = p[2 * k], p[2 * k + 1]
            if M and np.random.random() < (Q[lev[a]] if task else 0.):
                x = P[ptr % M].copy(); P[ptr % M] = S[b]; S[b] = x; ptr += 1
            t[:L] = S[a]; t[L:] = S[b]; h[0] = H[a]; h[1] = (H[b] + L) % W
            run(t, h, True); S[a] = t[:L]; S[b] = t[L:]; H[a] = h[0]; H[b] = (h[1] - L) % W; lev[a] = level(S[a]); lev[b] = level(S[b])
        if M:
            for _ in range(np.random.poisson(bg * N)): i = np.random.randint(N); x = P[ptr % M].copy(); P[ptr % M] = S[i]; S[i] = x; ptr += 1; lev[i] = level(S[i])
        for _ in range(np.random.poisson(mut * N * L)): i = np.random.randint(N); j = np.random.randint(L); S[i, j] = (S[i, j] + 1 + np.random.randint(15)) % 16; lev[i] = level(S[i])
    return ptr


def life(job):
    kind, pantry, bg, f, task, seed, N, epochs = job; r = np.random.default_rng(seed); S = np.zeros((N, L), np.int64); H = np.zeros(N, np.int64)
    if kind == "pantry": S[:N // 20] = ANC
    else: k = int(round((1 - f) * N)); S[:k] = r.integers(0, 16, (k, L)); S[k:k + N // 100] = ANC                        # f = share blank; 1% copiers put in
    P = np.zeros((int(pantry * N), L), np.int64); ptr = 0; hist = []; step = max(epochs // 100, 1); used = None
    for b in range(epochs // step):
        ptr = world(S, H, P, ptr, task, bg, 1e-3, step, seed * 1000 + b); c = copiers(S); n = c.sum(); blank = ((S == 0).all(1).sum() + (P == 0).all(1).sum()) / (N + len(P)); hist.append([(b + 1) * step, float(n / N), float(c @ np.arange(6) / max(n, 1)), float(blank)])
        if used is None and len(P) and ptr >= len(P): used = (b + 1) * step
    h = np.array(hist); late = h[-5:, 1].mean(); al = h[h[:, 1] > .03, 0]
    return dict(kind=kind, pantry=pantry, background=bg, blank_share=f, task=task, seed=seed, sites=N, peak_copiers=float(h[:, 1].max()), peak_time=float(h[h[:, 1].argmax(), 0]), last_alive=float(al.max()) if len(al) else 0., pantry_used_up=used, final_copiers=float(late), best_skill=float(h[h[:, 1] > .03, 2].max()) if len(al) else 0., history=hist)


if __name__ == "__main__":
    A = [("pantry", M, .3, None, True, s, 1024, int(M / .4 * (6 if M <= 200 else 1.5)) + 100) for M in (0, 25, 50, 100, 200, 400, 800) for s in (1, 2, 3)] + []
    B = [("share", 0, 0., f, False, s, 8192, 50) for f in (.1, .3, .5, .6, .7, .8, .9, .99) for s in (1, 2, 3)]
    with Pool(8) as p: R = p.map(life, sorted(A + B, key=lambda j: -j[-1]), chunksize=1)
    json.dump(R, open("data/toe_pass13118_closed.json", "w"), indent=1)
    for r in sorted(R, key=lambda r: (r["kind"], r["background"], r["pantry"], r["blank_share"] or 0, r["seed"])): print(*[round(v, 3) if isinstance(v, float) else v for k, v in r.items() if k != "history"])
