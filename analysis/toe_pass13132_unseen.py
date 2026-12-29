"""Pass 13132e: do lasting answers also serve a goal nobody has seen?  Four versions of the goal: roles as given (I), symbols 11/12 exchanged (A), 14/15 exchanged (B), both (AB).  A world meets only some of them, changing every 900 rounds; at the end its texts are tried on ALL four, including the unseen.
 census: the same question for all programs of up to 8 arithmetic symbols (what luck alone gives)."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13116_task import level
from toe_pass13126_lock import fresh, L
from toe_pass13129_rate import run
from toe_pass13130_moving import side, N, E0
V = np.array([np.arange(16)] * 4); V[1, [11, 12]] = 12, 11; V[2, [14, 15]] = 15, 14; V[3] = V[1][V[2]]; NAMES = ("I", "A", "B", "AB"); SETS = ((0,), (0, 1), (0, 2), (0, 3), (0, 1, 2))


@njit(cache=True)
def census(n, V):
    c = np.zeros(16, np.int64); g = np.zeros(L, np.int64); h = np.zeros(L, np.int64)
    for k in range(5**n):
        q = k; m = 0
        for i in range(n): g[i] = 11 + q % 5; q //= 5
        for v in range(4):
            for i in range(L): h[i] = V[v, g[i]]
            m |= (level(h) == 5) << v
        c[m] += 1
    return c


def one(j):
    met, s = j; r = np.random.default_rng([s, 7]); S, O, H, K = fresh(N); G = np.zeros(L, np.int64); G[:3] = 7, 2, 4; f = r.random(N) < .1; S[f] = G; O[f] = -1; lev = np.full(N, -1); now = 0
    for b in range(160):
        if b and b % 3 == 0 and len(met) > 1: new = met[(b // 3) % len(met)]; S[:] = V[now][S]; S[:] = V[new][S]; now = new; lev[:] = -1        # V are their own inverses
        run(S, O, H, K, side, .003, .03, E0, 0., 300, 1000 * s + b, 1, False, lev)
    S[:] = V[now][S]; live = (S == 7).any(1) & (S == 2).any(1) & (S == 4).any(1) & ((O == -1) | (H[:, 1] >= L)); return dict(met=[NAMES[i] for i in met], seed=s, top={NAMES[v]: float(np.mean([level(V[v][x]) == 5 for x in S[live]])) for v in range(4)}, uses_14_15=float(np.isin(S[live], (14, 15)).any(1).mean()))


if __name__ == "__main__":
    c = sum(census(n, V) for n in range(4, 9)); has = lambda *q: int(sum(c[m] for m in range(16) if all(m >> i & 1 for i in q))); luck = {"I": has(0), **{f"{NAMES[a]} given {'+'.join(NAMES[i] for i in met)}": [has(*met, a), has(*met)] for met in SETS for a in range(4) if a not in met}}; print(luck, flush=True); J = [(m, s) for s in range(6) for m in SETS]
    with Pool(2) as P: R = P.map(one, J, chunksize=1)
    json.dump(dict(luck=luck, worlds=R), open("data/toe_pass13132_unseen.json", "w"), indent=1)
    for m in SETS: print([NAMES[i] for i in m], [[round(x, 2) for x in r["top"].values()] for r in R if r["met"] == [NAMES[i] for i in m]], [round(r["uses_14_15"], 1) for r in R if r["met"] == [NAMES[i] for i in m]])
