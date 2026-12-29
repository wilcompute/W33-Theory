"""Pass 13136e: liars.  World of 13135e (fact nobody can look up, sightings wrong 1 in 5), but a share q of the texts always
reports the opposite of what is true, and reports TEN times as often.  The fact changes every 500 rounds.
Every text keeps the latest word of each witness it has heard of (merged at meetings, latest wins).  Opinion of honest texts =
 loud   : every report counts; tallied over the latest 200 reports heard of (names of reports, not of witnesses)
 voice  : one voice per witness, its latest word, if younger than 150 rounds
 trust  : as voice, but weighted by how often that witness agreed with what I saw myself (log-odds; may turn negative)"""
import json
from multiprocessing import Pool

import numpy as np
from numba import njit

SIDE = 20


@njit(cache=True)
def run(mode, q, T, seed):
    np.random.seed(seed)
    N = SIDE * SIDE
    liar = np.zeros(N, np.bool_)
    for i in np.random.permutation(N)[: int(round(q * N))]:
        liar[i] = True
    when = np.full((N, N), -(10**9))
    say = np.zeros((N, N))
    m = 200
    name, vote = np.full((N, m), -1, np.int64), np.zeros((N, m))
    bn, bv = np.zeros(m, np.int64), np.zeros(m)
    agree, total = np.zeros((N, N)), np.zeros((N, N))
    truth, clock = 1.0, 0
    hist = np.zeros(T // 50)
    for t in range(T):
        if t and t % 500 == 0:
            truth = -truth
        for i in range(N):
            if np.random.random() < (0.1 if liar[i] else 0.01):
                o = truth if np.random.random() > 0.2 else -truth
                if not liar[i] and mode == 2:
                    for w in range(N):
                        if w != i and t - when[i, w] < 100:
                            total[i, w] += 1
                            agree[i, w] += say[i, w] == o
                if liar[i]:
                    o = -truth
                clock += 1
                if mode == 0:
                    for z in range(m - 1, 0, -1):
                        name[i, z], vote[i, z] = name[i, z - 1], vote[i, z - 1]
                    name[i, 0], vote[i, 0] = clock, o
                else:
                    when[i, i], say[i, i] = t, o
        for _ in range(N):
            i = np.random.randint(N)
            d = np.random.randint(4)
            x, y = i // SIDE, i % SIDE
            j = ((x + (d == 0) - (d == 1)) % SIDE) * SIDE + (y + (d == 2) - (d == 3)) % SIDE
            if mode == 0:
                a = b = n = 0
                while n < m and (a < m or b < m):
                    p = name[i, a] if a < m else -1
                    r = name[j, b] if b < m else -1
                    if p < 0 and r < 0:
                        break
                    if p >= r:
                        bn[n], bv[n] = p, vote[i, a]
                        b += p == r
                        a += 1
                    else:
                        bn[n], bv[n] = r, vote[j, b]
                        b += 1
                    n += 1
                for z in range(m):
                    name[i, z] = name[j, z] = bn[z] if z < n else -1
                    vote[i, z] = vote[j, z] = bv[z] if z < n else 0
            else:
                for w in range(N):
                    if when[i, w] > when[j, w]:
                        when[j, w], say[j, w] = when[i, w], say[i, w]
                    elif when[j, w] > when[i, w]:
                        when[i, w], say[i, w] = when[j, w], say[j, w]
        if t % 50 == 49:
            ok = n = 0.0
            for i in range(N):
                if liar[i]:
                    continue
                s = 0.0
                if mode == 0:
                    s = vote[i].sum()
                else:
                    for w in range(N):
                        if t - when[i, w] < 150:
                            g = 1.0
                            if mode == 2:
                                g = np.log((agree[i, w] + 1) / (total[i, w] - agree[i, w] + 1))
                            s += g * say[i, w]
                n += 1
                ok += 1.0 if s * truth > 0 else (0.5 if s == 0 else 0.0)
            hist[t // 50] = ok / n
    return hist


def one(j):
    md, q, s = j
    h = run(md, q, 6000, s)
    k = np.arange(len(h)) % 10 >= 5  # second half of each period between changes
    first, last = slice(0, 40), slice(-40, None)
    return dict(mode=("loud", "voice", "trust")[md], liars=q, seed=s, early=float(h[first][k[first]].mean()), late=float(h[last][k[last]].mean()))


if __name__ == "__main__":
    J = [(md, q, s) for s in range(3) for q in (0.0, 0.05, 0.15, 0.3, 0.45, 0.6, 0.8) for md in range(3)]
    with Pool(5) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13136_liars.json", "w"), indent=1)
    for md in ("loud", "voice", "trust"):
        for q in (0.0, 0.05, 0.15, 0.3, 0.45, 0.6, 0.8):
            z = [r for r in R if r["mode"] == md and r["liars"] == q]
            print(md, "liars", q, "right early %.2f late %.2f" % (np.mean([r["early"] for r in z]), np.mean([r["late"] for r in z])), flush=True)
