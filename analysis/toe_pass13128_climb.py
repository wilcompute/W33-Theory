"""Pass 13128e: do learning worlds with walls climb higher?  World of 13127c (random texts, page law, a skilled program may exchange its neighbour's page for a blank one).  New: symbol 5 in a finished page protects it from that exchange.
none: 5 means nothing;  absolute: never exchanged;  contest: exchanged only by a program of a higher level.
check: symbol 6 as in 13128d (a finished page I wrote that differs from my text is exchanged for a blank one): does accuracy stop learning?  both: contest + check."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13116_task import level
from toe_pass13126_lock import step, families, fresh, L
from toe_pass13127_page import Q


@njit(cache=True)
def learn(S, O, H, K, side, w, B, mut, T, seed, lev, mode, chk):
    np.random.seed(seed); N = side * side
    for t in range(T * N):
        i = np.random.randint(N); d = np.random.randint(4); x, y = i // side, i % side; j = ((x + (d == 0) - (d == 1)) % side) * side + (y + (d == 2) - (d == 3)) % side
        if O[i] == -1 or O[i] == 9 or H[i, 1] >= L:
            if lev[i] < 0: lev[i] = level(S[i])
            if np.random.random() < B * Q[lev[i]]:
                wall = False
                if mode and (O[j] == -1 or H[j, 1] >= L):
                    for c in range(L): wall |= S[j, c] == 5
                if wall and mode == 2:
                    if lev[j] < 0: lev[j] = level(S[j])
                    wall = lev[i] <= lev[j]
                if not wall: S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0; lev[j] = 0
        if chk and O[j] == d and H[j, 1] >= L and (O[i] == -1 or O[i] == 9 or H[i, 1] >= L):
            c6 = c7 = df = False
            for c in range(L): c6 |= S[i, c] == 6; c7 |= S[i, c] == 7; df |= S[i, c] != S[j, c]
            if c6 and c7 and df: S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0; lev[j] = 0; continue
        a = K[j]; step(S, O, H, K, i, j, d, False, 0, 1)
        if K[j] != a: lev[j] = -1
        if np.random.random() < w: j = np.random.randint(N); S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0; lev[j] = 0
        if np.random.random() < mut * L: j = np.random.randint(N); S[j, np.random.randint(L)] = np.random.randint(16); lev[j] = -1


MODES = dict(none=(0, False), absolute=(1, False), contest=(2, False), check=(0, True), both=(2, True)); side = 40; N = side * side


def one(j):
    mode, B, s = j; r = np.random.default_rng(s); S, O, H, K = fresh(N); S[:] = r.integers(0, 16, S.shape); O[:] = -1; lev = np.full(N, -1); h = []
    for b in range(60):
        learn(S, O, H, K, side, .003, B, 3e-5, 300, 1000 * s + b, lev, *MODES[mode]); n = np.zeros(6); v = u = 0; c = families(S, 0, 1)
        for x, k in c: n[level(np.array(x))] += k / N; v += k / N * (5 in x); u += k / N * (6 in x)
        h.append([v, *n.tolist(), u])
    return dict(mode=mode, B=B, seed=s, history=h, winners=[[list(map(int, x)), k, int(level(np.array(x)))] for x, k in c[:3]])


if __name__ == "__main__":
    with Pool(5) as P: R = P.map(one, [(m, B, s) for m in MODES for B in (.01, .03) for s in range(6)], chunksize=1)
    json.dump(R, open("data/toe_pass13128_climb.json", "w"))
    for m in MODES:
        for B in (.01, .03): q = [np.array(r["history"][-10:]).mean(0) for r in R if r["mode"] == m and r["B"] == B]; print(m, B, "walls", round(np.mean([x[0] for x in q]), 2), "checks", round(np.mean([x[7] for x in q]), 2), "all", round(np.mean([x[1:7].sum() for x in q]), 2), "level>=3 share", [round(x[4:7].sum() / max(x[1:7].sum(), 1e-9), 2) for x in q], "level 5 share", [round(x[6] / max(x[1:7].sum(), 1e-9), 2) for x in q])
