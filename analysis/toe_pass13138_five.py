"""Pass 13138d2: all 4140 ways to give letters to the 8 places of the flat pattern (same letters in every cell): which leave no birth
rule and no pair undecided?  And how many copying errors does the smallest alphabet forgive?"""
import json
from collections import Counter

import numpy as np
from toe_pass13137_letters import grow
from toe_pass13138_alphabet import cost, rules


def partitions(n):
    def go(p, k):
        if len(p) == n:
            yield p
            return
        for i in range(k + 1):
            yield from go(p + [i], max(k, i + 1))

    yield from go([0], 1)


def reduced(l, t, p):
    tab, pair = {}, {}
    for a, b, c, d, e in t:
        tab.setdefault((tuple(sorted((l[a], l[b], l[c]))), l[d]), {})[l[e]] = 1
    for a, b, n in p:
        pair.setdefault(tuple(sorted((l[a], l[b]))), {})[int(n)] = 1
    return tab, pair


if __name__ == "__main__":
    t, p, start = rules()
    K = 8
    tb, tag, pb = np.zeros(K**4, np.int64), np.zeros(K**4, np.int64), np.zeros(K * K, np.int64)
    good, z = [], 0
    for q in partitions(8):
        z += 1
        if cost(np.tile(q, 8), t, p, K, tb, tag, z, pb) == 0:
            good.append(q)
    n = Counter(max(q) + 1 for q in good)
    best = min(good, key=max)
    print("ways", z, "without doubt", len(good), "by number of letters", dict(n), best)
    l = np.tile(best, 8).tolist()
    tab, pair = reduced(l, t, p)
    names = {}
    runs = []
    for eps in (0, 0.001, 0.003, 0.01, 0.03):
        for s in range(3 if eps else 1):
            g = grow(tab, pair, [l[x] for x in start], max(best) + 1, 1500, s, eps)
            runs.append(dict(eps=eps, seed=s, **{k: g[k] for k in ("unclosable", "off_rule", "balls")}))
            print(eps, s, g["unclosable"], g["off_rule"], np.round(g["balls"][1:5]), flush=True)
    json.dump(dict(ways=z, good=good, by_letters={str(k): v for k, v in n.items()}, best=best, rules=[[list(a[0]), a[1], next(iter(v))] for a, v in sorted(tab.items())], pairs=[[*a, next(iter(v))] for a, v in sorted(pair.items())], runs=runs), open("../data/toe_pass13138_five.json", "w"), indent=1)
