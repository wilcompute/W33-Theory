"""Pass 13131f: when does evolution prefer an answer that change cannot touch?  13130e: worlds whose goal flips (roles of x and y exchanged) ended with one text that solves both versions.  Luck or selection?
 all : every program of up to 8 arithmetic symbols: how many of those that solve the hardest version also solve the other?
 worlds : goal fixed / flipping every 900, 3000, 12000 rounds; 48000 rounds; share of texts, among those solving the version asked, that solve both."""
import json, numpy as np
from numba import njit
from multiprocessing import Pool
from toe_pass13126_lock import fresh, L
from toe_pass13129_rate import run, lv
from toe_pass13130_moving import side, N, E0


@njit(cache=True)
def census(n):
    a = b = 0; g = np.zeros(L, np.int64)
    for c in range(5**n):
        q = c
        for i in range(n): g[i] = 11 + q % 5; q //= 5
        if lv(g, False) == 5: a += 1; b += lv(g, True) == 5
    return a, b


def one(j):
    per, s = j; r = np.random.default_rng([s, 5]); S, O, H, K = fresh(N); G = np.zeros(L, np.int64); G[:3] = 7, 2, 4; f = r.random(N) < .1; S[f] = G; O[f] = -1; lev = np.full(N, -1); h = []
    for b in range(160):
        sw = per > 0 and (b // per) % 2 == 1
        if per and b % per == 0: lev[:] = -1
        run(S, O, H, K, side, .003, .03, E0, 0., 300, 1000 * s + b, 2, sw, lev)
        if b % 10 == 9: live = (S == 7).any(1) & (S == 2).any(1) & (S == 4).any(1) & ((O == -1) | (H[:, 1] >= L)); q = np.array([(lv(x, sw), lv(x, not sw)) for x in S[live]]); h.append([float((q[:, 0] == 5).mean()), float((q == 5).all(1).mean()), float((q >= 3).all(1).mean())])
    return dict(period=300 * per, seed=s, history=h)


if __name__ == "__main__":
    C = {n: list(map(int, census(n))) for n in range(4, 9)}; print("programs solving one / both", C, flush=True); J = [(p, s) for s in range(8) for p in (0, 3, 10, 40)]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(dict(census=C, worlds=R), open("data/toe_pass13131_lasting.json", "w"))
    for p in (0, 900, 3000, 12000): print(p, "top / both", [(round(np.mean([x[0] for x in r["history"][-4:]]), 2), round(np.mean([x[1] for x in r["history"][-4:]]), 2)) for r in R if r["period"] == p])
