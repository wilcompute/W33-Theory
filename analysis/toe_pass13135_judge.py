"""Pass 13135e: disputes without a judge.  900 texts on a sheet, one yes/no fact nobody may look up.  Now and then a text
sees for itself, and errs with chance eps.  Neighbours meet and settle:
 last  : the listener takes over the opinion of the speaker
 voices: each keeps a tally; at a meeting tallies are added (echoes count again), opinion = sign
 names : each keeps the latest m sightings WITH the name of the sighting; at a meeting lists are joined, a name counts once
Half way the fact changes.  Read: share of texts that are right before the change, and after it."""
import json
from multiprocessing import Pool

import numpy as np
from numba import njit

SIDE = 30


@njit(cache=True)
def run(mode, m, eps, see, T, seed):
    np.random.seed(seed)
    N = SIDE * SIDE
    op = np.where(np.random.random(N) < 0.5, 1, -1)
    tally = np.zeros(N)
    name = np.full((N, m), -1, np.int64)
    vote = np.zeros((N, m), np.int64)
    bn, bv = np.zeros(m, np.int64), np.zeros(m, np.int64)
    truth, clock = 1, 0
    hist = np.zeros(T)
    for t in range(T):
        if t == T // 2:
            truth = -1
        for _ in range(N):
            if np.random.random() < see:
                i = np.random.randint(N)
                o = truth if np.random.random() > eps else -truth
                clock += 1
                op[i] = o
                tally[i] += o
                if mode == 2:
                    for z in range(m - 1, 0, -1):
                        name[i, z], vote[i, z] = name[i, z - 1], vote[i, z - 1]
                    name[i, 0], vote[i, 0] = clock, o
            i = np.random.randint(N)
            d = np.random.randint(4)
            x, y = i // SIDE, i % SIDE
            j = ((x + (d == 0) - (d == 1)) % SIDE) * SIDE + (y + (d == 2) - (d == 3)) % SIDE
            if mode == 0:
                op[j] = op[i]
            elif mode == 1:
                s = tally[i] + tally[j]
                if abs(s) > 1e12:
                    s *= 0.5
                tally[i] = tally[j] = s
            else:
                a = b = n = 0
                while n < m and (a < m or b < m):
                    p = name[i, a] if a < m else -1
                    q = name[j, b] if b < m else -1
                    if p < 0 and q < 0:
                        break
                    if p >= q:
                        bn[n], bv[n] = p, vote[i, a]
                        b += p == q
                        a += 1
                    else:
                        bn[n], bv[n] = q, vote[j, b]
                        b += 1
                    n += 1
                for z in range(m):
                    name[i, z] = name[j, z] = bn[z] if z < n else -1
                    vote[i, z] = vote[j, z] = bv[z] if z < n else 0
        if mode == 0:
            hist[t] = (op == truth).mean()
        elif mode == 1:
            hist[t] = (tally * truth > 0).mean() + 0.5 * (tally == 0).mean()
        else:
            s = vote.sum(1)
            hist[t] = (s * truth > 0).mean() + 0.5 * (s == 0).mean()
    return hist


def one(j):
    mode, m, eps, s = j
    h = run(mode, m, eps, 0.001, 4000, s)
    a, b = h[1000:2000].mean(), h[3000:].mean()
    after = h[2000:]
    return dict(mode=("last", "voices", "names")[mode], m=m, eps=eps, seed=s, before=float(a), after=float(b), rounds_to_change=int(np.argmax(after > 0.75)) if (after > 0.75).any() else None)


if __name__ == "__main__":
    J = [(md, m, e, s) for e in (0.2, 0.4) for md, m in ((0, 1), (1, 1), (2, 5), (2, 21), (2, 101)) for s in range(8)]
    with Pool(5) as p:
        R = p.map(one, J, chunksize=2)
    json.dump(R, open("data/toe_pass13135_judge.json", "w"), indent=1)
    for e in (0.2, 0.4):
        for md, m in (("last", 1), ("voices", 1), ("names", 5), ("names", 21), ("names", 101)):
            q = [r for r in R if (r["mode"], r["m"], r["eps"]) == (md, m, e)]
            print("eps", e, md, m, "right before %.2f after %.2f" % (np.mean([r["before"] for r in q]), np.mean([r["after"] for r in q])), "worlds wrong before", sum(r["before"] < 0.5 for r in q), "after", sum(r["after"] < 0.5 for r in q), "rounds", [r["rounds_to_change"] for r in q], flush=True)
