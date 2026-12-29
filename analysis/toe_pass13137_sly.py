"""Pass 13137e: half-honest liars, sly liars, forged names.  World of 13136e, two facts: A (easily seen, 1 in 100 per round) and
B (rarely seen, 1 in 1000); both change every 500 rounds; own sightings wrong 1 in 5; a liar reports 10 times as often as A is seen.
liars 'half'  : each report is wrong with chance l
      'sly'   : always true about A, always false about B
      'forged': always wrong, and signs every report with one of K fresh-looking names
rules 'voice' : one voice per name;  'pooled': name weighed by its record against my own sightings, A and B together;
      'topic' : record kept per topic;  'known': pooled, but a name I have never been able to test counts nothing (all rules but
      voice start at weight 0, so 'known' = pooled; 'kind' starts newcomers with a small bonus)
Score: share of honest texts right about B, late, second half of each period."""
import json
from multiprocessing import Pool

import numpy as np
from numba import njit

SIDE = 20
RULES = ("voice", "pooled", "topic", "kind")


@njit(cache=True)
def run(rule, kind, l, q, K, T, seed):
    np.random.seed(seed)
    N = SIDE * SIDE
    liar = np.zeros(N, np.bool_)
    lid = np.full(N, -1)
    nl = 0
    for i in np.random.permutation(N)[: int(round(q * N))]:
        liar[i] = True
        lid[i] = nl
        nl += 1
    W = N + (nl * K if kind == 2 else 0)
    when = np.full((N, W, 2), -(10**6), np.int32)
    say = np.zeros((N, W, 2), np.int8)
    ag, to = np.zeros((N, W, 2), np.float32), np.zeros((N, W, 2), np.float32)
    truth = np.ones(2)
    see = np.array([0.01, 0.001])
    hist = np.zeros((T // 50, 2))
    for t in range(T):
        if t and t % 500 == 0:
            truth[0], truth[1] = -truth[0], (truth[1] if np.random.random() < 0.5 else -truth[1])
        for i in range(N):
            for f in range(2):
                if liar[i]:
                    if np.random.random() < 0.1:
                        wrong = (np.random.random() < l) if kind == 0 else (f == 1 if kind == 1 else True)
                        w = N + lid[i] * K + np.random.randint(K) if kind == 2 else i
                        when[i, w, f], say[i, w, f] = t, int(-truth[f] if wrong else truth[f])
                elif np.random.random() < see[f]:
                    o = truth[f] if np.random.random() > 0.2 else -truth[f]
                    for w in range(W):
                        if w != i and t - when[i, w, f] < 100:
                            to[i, w, f] += 1
                            ag[i, w, f] += say[i, w, f] == o
                    when[i, i, f], say[i, i, f] = t, int(o)
        for _ in range(N):
            i = np.random.randint(N)
            d = np.random.randint(4)
            x, y = i // SIDE, i % SIDE
            j = ((x + (d == 0) - (d == 1)) % SIDE) * SIDE + (y + (d == 2) - (d == 3)) % SIDE
            for w in range(W):
                for f in range(2):
                    if when[i, w, f] > when[j, w, f]:
                        when[j, w, f], say[j, w, f] = when[i, w, f], say[i, w, f]
                    elif when[j, w, f] > when[i, w, f]:
                        when[i, w, f], say[i, w, f] = when[j, w, f], say[j, w, f]
        if t % 50 == 49:
            for f in range(2):
                ok = n = 0.0
                for i in range(N):
                    if liar[i]:
                        continue
                    s = 0.0
                    for w in range(W):
                        if t - when[i, w, f] < 300:
                            if w == i:
                                g = np.log(4.0)
                            elif rule == 0:
                                g = 1.0
                            else:
                                a, b = (ag[i, w, f], to[i, w, f]) if rule == 2 else (ag[i, w, 0] + ag[i, w, 1], to[i, w, 0] + to[i, w, 1])
                                g = np.log((a + (2.0 if rule == 3 else 1.0)) / (b - a + 1.0))
                            s += g * say[i, w, f]
                    n += 1
                    ok += 1.0 if s * truth[f] > 0 else (0.5 if s == 0 else 0.0)
                hist[t // 50, f] = ok / n
    return hist


def one(j):
    rule, kind, l, q, K, T, s = j
    h = run(rule, kind, l, q, K, T, s)
    k = np.arange(len(h)) % 10 >= 5
    k[: len(h) // 2] = False
    return dict(rule=RULES[rule], liar=("half", "sly", "forged")[kind], lies=l, share=q, names=K, seed=s, A=float(h[k, 0].mean()), B=float(h[k, 1].mean()))


if __name__ == "__main__":
    J = []
    for s in range(3):
        for rule in range(4):
            J += [(rule, 0, l, 0.6, 1, 6000, s) for l in (0.5, 0.65, 0.8, 1.0)]
            J += [(rule, 1, 1.0, q, 1, 6000, s) for q in (0.15, 0.3, 0.6)]
            J += [(rule, 2, 1.0, 0.3, K, 3000, s) for K in (1, 10)]
    with Pool(4) as p:
        R = p.map(one, J, chunksize=1)
    json.dump(R, open("../data/toe_pass13137_sly.json", "w"), indent=1)
    for key in dict.fromkeys((r["liar"], r["lies"], r["share"], r["names"]) for r in R):
        print(key, {u: tuple(round(float(np.mean([r[f] for r in R if (r["liar"], r["lies"], r["share"], r["names"], r["rule"]) == (*key, u)])), 2) for f in "AB") for u in RULES}, flush=True)
