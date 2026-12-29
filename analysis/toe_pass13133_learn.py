"""Pass 13133d: how many examples teach the whole?  The world of 13129 (contest walls, own error rate),
but a text is judged only on m examples (x,y), not on all 256.  Examples stay fixed, or are drawn anew
every GAP rounds.  At the end every living text is tried on all 256 inputs, which no text ever met.
 census: every arithmetic program of up to 8 symbols that fits m random examples - how many are wholly right?
 teach : the smallest sets of examples that only wholly right programs (up to 8 symbols) can pass."""
import itertools
import json
import sys
import time
from multiprocessing import Pool

import numpy as np
from numba import njit
from toe_pass13116_task import answer, level
from toe_pass13126_lock import L, fresh

src = open(__file__.replace("13133_learn", "13129_rate"), encoding="utf-8").read()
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
    m, gap, s = j  # gap 0: fixed examples; else new examples every gap blocks of 300 rounds
    r = np.random.default_rng([s, m, 99])
    S, O, H, K = fresh(N)
    G = np.zeros(L, np.int64)
    G[:3] = 7, 2, 4
    f = r.random(N) < 0.1
    S[f] = G
    O[f] = -1
    lev = np.full(N, -1)
    ex = r.integers(0, 16, (m, 2)) if m else np.array([(x, y) for x in range(16) for y in range(16)])
    seen = [ex]
    h = []
    for q in range(120):
        if gap and q and q % gap == 0:
            ex = r.integers(0, 16, (m, 2))
            seen.append(ex)
            lev[:] = -1
        run(S, O, H, K, side, 0.003, 0.03, E0, 0.0, 300, 1000 * s + q, 1, ex, lev)
        if q % 10 == 9:
            live = (S == 7).any(1) & (S == 2).any(1) & (S == 4).any(1) & ((O == -1) | (H[:, 1] >= L))
            z = S[live]
            h.append([float(live.mean()), float(np.mean([lv(x, ex) == 5 for x in z])) if len(z) else 0, float(np.mean([level(x) == 5 for x in z])) if len(z) else 0])
    return dict(m=m, gap=gap, seed=s, examples_met=int(len({tuple(v) for v in np.concatenate(seen)})), history=h)


@njit(cache=True)
def table(n):
    M = 5**n
    out = np.zeros((M, 256), np.uint8)
    g = np.zeros(n, np.int64)
    for k in range(M):
        q = k
        for i in range(n):
            g[i] = 11 + q % 5
            q //= 5
        for x in range(16):
            for y in range(16):
                out[k, 16 * x + y] = answer(g, x, y)
    return out


def census():
    F, W = {}, {}
    for n in range(1, 9):
        u, c = np.unique(table(n), axis=0, return_counts=True)
        for a, b in zip(u, c):
            F[a.tobytes()] = F.get(a.tobytes(), 0) + int(b)
    U = np.array([np.frombuffer(k, np.uint8) for k in F])
    c = np.array(list(F.values()))
    X, Y = np.divmod(np.arange(256), 16)
    t = ((3 * X + 2 * Y) % 16) ^ X
    A = U == t  # which inputs each function gets right
    right = A.all(1)
    r = np.random.default_rng(0)
    luck = {}
    for m in (1, 2, 3, 4, 6, 8, 12):
        v = []
        for _ in range(400):
            i = r.integers(0, 256, m)
            fit = A[:, i].all(1)
            v.append(c[right].sum() / c[fit].sum())
        luck[m] = [float(np.mean(v)), float(np.mean(np.array(v) > 0.999))]
    B = A[~right]
    single = [int(i) for i in range(256) if not B[:, i].any()]
    pairs = [(i, j) for i in range(256) for j in range(i) if not (B[:, i] & B[:, j]).any()]
    tri = None
    if not pairs:
        best = np.argsort(B.sum(0))[:60]
        tri = [(int(i), int(j), int(k)) for i, j, k in itertools.combinations(best, 3) if not (B[:, i] & B[:, j] & B[:, k]).any()]
    show = lambda z: [divmod(int(i), 16) for i in z]
    return dict(programs=int(c.sum()), functions=len(U), right_programs=int(c[right].sum()), luck=luck, singles=len(single), pairs=len(pairs), first_pair=show(pairs[0]) if pairs else None, triples_in_best60=len(tri) if tri is not None else None, first_triple=show(tri[0]) if tri else None, hardest_wrong_share=float(B.mean(1).max()))


if __name__ == "__main__":
    if sys.argv[1] == "census":
        c = census()
        print(json.dumps(c), flush=True)
        json.dump(c, open("data/toe_pass13133_census.json", "w"), indent=1)
    else:
        lo, hi = int(sys.argv[2]), int(sys.argv[3])
        J = [(m, g, s) for s in range(lo, hi) for m, g in ((1, 0), (1, 3), (1, 1), (2, 0), (2, 3), (4, 0), (4, 3), (8, 0), (0, 0))]
        t = time.time()
        out = []
        with Pool(5) as P:
            for x in P.imap_unordered(one, J):
                out.append(x)
                print(x["m"], x["gap"], x["seed"], "met", x["examples_met"], "fit/right", [round(v, 2) for v in x["history"][-1]], round(time.time() - t), flush=True)
                json.dump(out, open(f"data/toe_pass13133_learn_{lo}.json", "w"), indent=1)
