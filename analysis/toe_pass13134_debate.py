"""Pass 13134f: who asks the questions?  Learning world of 13133 with ONE question at a time (new every 300 rounds).
 random: any of the 256.   dispute: two living texts are drawn; if they answer some question differently, one such question is asked."""
import itertools
import json
import sys
import time
from multiprocessing import Pool

import numpy as np
from numba import njit
from toe_pass13116_task import answer, level
from toe_pass13126_lock import L, fresh

src = open(__file__.replace("13134_debate", "13129_rate"), encoding="utf-8").read()
a = src.index("@njit(cache=True)\ndef run(")
b = src.index("side = 40; N")
from toe_pass13126_lock import step  # noqa: E402
from toe_pass13127_page import Q  # noqa: E402


@njit(cache=True)
def lv(g, ex):
    ok = np.ones(5, np.bool_)
    for e in range(len(ex)):
        x, y = ex[e, 0], ex[e, 1]
        r = answer(g, x, y)
        T = (x, (x + y) % 16, (2 * x + y) % 16, ((2 * x + y) % 16) ^ x, ((3 * x + 2 * y) % 16) ^ x)
        for k in range(5):
            if r != T[k]:
                ok[k] = False
    top = 0
    for k in range(5):
        if ok[k]:
            top = k + 1
    return top


exec(src[a:b].replace("cache=True", "cache=False"))
side, N, E0 = 40, 1600, 0.04


def one(j):
    kind, s = j
    r = np.random.default_rng([s, 77])
    S, O, H, K = fresh(N)
    G = np.zeros(L, np.int64)
    G[:3] = 7, 2, 4
    f = r.random(N) < 0.1
    S[f] = G
    O[f] = -1
    lev = np.full(N, -1)
    h = []
    for q in range(100):
        ex = r.integers(0, 16, (1, 2))
        if kind == "dispute":
            z = np.nonzero((S == 7).any(1) & (S == 2).any(1) & (S == 4).any(1) & ((O == -1) | (H[:, 1] >= L)))[0]
            for _ in range(20):
                a, b = S[r.choice(z, 2)]
                d = [(x, y) for x in range(16) for y in range(16) if answer(a, x, y) != answer(b, x, y)]
                if d:
                    ex = np.array([d[r.integers(len(d))]])
                    break
        lev[:] = -1
        run(S, O, H, K, side, 0.003, 0.03, E0, 0.0, 300, 1000 * s + q, 1, ex, lev)
        z = S[(S == 7).any(1) & (S == 2).any(1) & (S == 4).any(1) & ((O == -1) | (H[:, 1] >= L))]
        h.append(float(np.mean([level(x) == 5 for x in z])) if len(z) else 0)
    return dict(kind=kind, seed=s, right=h)


if __name__ == "__main__":
    J = [(k, s) for s in range(8) for k in ("random", "dispute")]
    with Pool(5) as P:
        R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13134_debate.json", "w"), indent=1)
    for k in ("random", "dispute"):
        q = [np.array(r["right"]) for r in R if r["kind"] == k]
        print(k, "rounds to half right", [int((np.argmax(x > 0.5) + 1) * 300) if (x > 0.5).any() else None for x in q], "end", [round(float(x[-5:].mean()), 2) for x in q])
