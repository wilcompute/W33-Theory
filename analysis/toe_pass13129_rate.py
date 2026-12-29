"""Pass 13129d: worlds that choose their own error rate.  Each text writes with error chance E0*2^-m per cell, m = number of symbols 6 it contains; every 6 also costs time (it skips a meeting with chance COST*m).
No other damage.  Law aids and contest walls of 13126/13128.  Worlds: still (no task), task (levels of 13116), moving (the roles of x and y are exchanged every 3000 rounds).   dummy: the same start, but the seven symbols are inert (8) instead of 6, a control for the space they take.
 long: the same for 72000 rounds.  Start with no care (m=0) and with much care (m=7): do both arrive at the same m?"""
import json, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13116_task import level
from toe_pass13126_lock import step, fresh, L
from toe_pass13127_page import Q


@njit(cache=True)
def lv(g, swap):
    if not swap: return level(g)
    h = g.copy()
    for c in range(L):
        if g[c] == 11: h[c] = 12
        elif g[c] == 12: h[c] = 11
        elif g[c] == 14: h[c] = 15
        elif g[c] == 15: h[c] = 14
    return level(h)


@njit(cache=True)
def run(S, O, H, K, side, w, B, E0, cost, T, seed, kind, swap, lev):
    np.random.seed(seed); N = side * side
    for t in range(T * N):
        i = np.random.randint(N); d = np.random.randint(4); x, y = i // side, i % side; j = ((x + (d == 0) - (d == 1)) % side) * side + (y + (d == 2) - (d == 3)) % side
        if np.random.random() < w: z = np.random.randint(N); S[z] = 0; O[z] = 9; H[z] = 0; K[z] = 0; lev[z] = 0
        if not (O[i] == -1 or H[i, 1] >= L): continue
        m = 0
        for c in range(L): m += S[i, c] == 6
        if np.random.random() < cost * m: continue
        if kind:
            if lev[i] < 0: lev[i] = lv(S[i], swap)
            if np.random.random() < B * Q[lev[i]]:
                if lev[j] < 0: lev[j] = lv(S[j], swap)
                if lev[i] > lev[j]: S[j] = 0; O[j] = 9; H[j] = 0; K[j] = 0; lev[j] = 0
        a = K[j]; was = H[j, 1]; step(S, O, H, K, i, j, d, False, 0, 1)
        if K[j] != a: lev[j] = -1
        if O[j] == d and was < L and H[j, 1] >= L:                                   # page finished now: copying errors strike
            e = E0 * 2.**(-m)
            for c in range(L):
                if np.random.random() < e: S[j, c] = np.random.randint(16)


side = 40; N = side * side; E0 = .04


def one(j):
    kind, m0, cost, s, sym, blocks = j; r = np.random.default_rng(s); S, O, H, K = fresh(N); G = np.zeros(L, np.int64); G[:3] = 7, 2, 4; G[3:3 + m0] = sym; f = r.random(N) < .1; S[f] = G; O[f] = -1; lev = np.full(N, -1); h = []
    for b in range(blocks):
        sw = kind == 2 and (b // 10) % 2 == 1
        if kind == 2 and b % 10 == 0: lev[:] = -1
        run(S, O, H, K, side, .003, .03, E0, cost, 300, 1000 * s + b, kind, sw, lev); live = (S == 7).any(1) & (S == 2).any(1) & (S == 4).any(1) & ((O == -1) | (H[:, 1] >= L)); m = (S[live] == 6).sum(1); l = np.array([lv(x, sw) for x in S[live]]); h.append([float(live.mean()), float(m.mean()) if live.any() else -1., float((l >= 3).mean()) if live.any() else 0., float((l == 5).mean()) if live.any() else 0.])
    return dict(world=("still", "task", "moving")[kind], start=m0, cost=cost, symbol=sym, blocks=blocks, seed=s, history=h)


if __name__ == "__main__":
    J = [(k, m, c, s, 6, 60) for k in (0, 1, 2) for m in (0, 7) for c in (0., .05) for s in range(6)] + [(1, 7, 0., s, 8, 60) for s in range(6)] + [(k, m, 0., s, 6, 240) for k in (0, 1) for m in (0, 7) for s in range(4)]
    with Pool(5) as P: R = P.map(one, J[::-1], chunksize=1)[::-1]
    json.dump(R, open("data/toe_pass13129_rate.json", "w"))
    for k in ("still", "task", "moving"):
        for c in (0., .05):
            for m in (0, 7): q = [np.mean(r["history"][-20:], 0) for r in R if (r["world"], r["cost"], r["start"], r["symbol"], r["blocks"]) == (k, c, m, 6, 60)]; print(k, "cost", c, "start", m, "life", [round(float(x[0]), 2) for x in q], "care", [round(float(x[1]), 1) for x in q], "lev>=3", [round(float(x[2]), 2) for x in q], "lev5", [round(float(x[3]), 2) for x in q])
    for n, z in (("dummy", ("task", 7, 8, 60)), *((f"long {k} {m}", (k, m, 6, 240)) for k in ("still", "task") for m in (0, 7))): print(n, [[[round(float(v), 2) for v in np.mean(r["history"][b - 20:b], 0)] for b in range(60, r["blocks"] + 1, 60)] for r in R if (r["world"], r["start"], r["symbol"], r["blocks"]) == z])
