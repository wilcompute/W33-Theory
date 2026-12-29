"""Pass 13138d: the smallest alphabet for flat space, found by evolution.  64 kinds of places (13137) are written with K letters.
Variation: a kind of place changes its letter (or two swap).  Selection: fewer births whose letter is not decided by the letters
of parents and the text behind, fewer pairs whose number of families is not decided.  0 = every rule has one answer.
Then growth from one family with the found alphabet, no coordinates."""
import json
import sys
from multiprocessing import Pool

import numpy as np
from numba import njit
from toe_pass13137_letters import grow, table


def rules():
    tab, pair, start, nl = table((2, 2, 2))
    t = np.array([(*f, b, next(iter(v))) for (f, b), v in tab.items()])
    p = np.array([(a, b, max(v)) for (a, b), v in pair.items()])
    return t, p, start


@njit(cache=True)
def cost(l, t, p, K, tb, tag, stamp, pb):
    bad = 0
    for i in range(len(t)):
        a, b, c = l[t[i, 0]], l[t[i, 1]], l[t[i, 2]]
        if a > b:
            a, b = b, a
        if b > c:
            b, c = c, b
        if a > b:
            a, b = b, a
        k = ((a * K + b) * K + c) * K + l[t[i, 3]]
        e = l[t[i, 4]]
        if tag[k] != stamp:
            tag[k], tb[k] = stamp, e
        elif tb[k] != e:
            bad += 1
    pb[:] = 0
    for i in range(len(p)):
        a, b = l[p[i, 0]], l[p[i, 1]]
        if a > b:
            a, b = b, a
        k = a * K + b
        if pb[k] and pb[k] != p[i, 2]:
            bad += 12
        pb[k] = p[i, 2]
    return bad


@njit(cache=True)
def evolve(t, p, K, steps, seed):
    np.random.seed(seed)
    l = np.random.randint(0, K, 64)
    tb, tag, pb = np.zeros(K**4, np.int64), np.zeros(K**4, np.int64), np.zeros(K * K, np.int64)
    z = 1
    c = cost(l, t, p, K, tb, tag, z, pb)
    best, bl, when = c, l.copy(), 0
    for s in range(steps):
        T = 25.0 * (0.02 ** (s / steps))
        i, j = np.random.randint(64), np.random.randint(64)
        a, b = l[i], l[j]
        if np.random.random() < 0.5:
            l[i], l[j] = b, a
        else:
            l[i] = np.random.randint(K)
            j = i
        z += 1
        n = cost(l, t, p, K, tb, tag, z, pb)
        if n <= c or np.random.random() < np.exp((c - n) / T):
            c = n
            if c < best:
                best, bl, when = c, l.copy(), s
                if c == 0:
                    break
        elif j == i:
            l[i] = a
        else:
            l[i], l[j] = a, b
    return best, bl, when


def one(a):
    K, seed, steps = a
    t, p, start = rules()
    b, l, w = evolve(t, p, K, steps, seed)
    return K, seed, int(b), l.tolist(), int(w)


if __name__ == "__main__":
    steps = int(sys.argv[1])
    with Pool(6) as pool:
        R = pool.map(one, [(K, s, steps) for K in (32, 16, 12, 10, 8, 7, 6, 5, 4) for s in range(12)], chunksize=1)
    t, p, start = rules()
    out = []
    for K in (32, 16, 12, 10, 8, 7, 6, 5, 4):
        q = sorted((x for x in R if x[0] == K), key=lambda x: x[2])
        l = q[0][3]
        r = dict(letters=K, used=len(set(l)), undecided=[x[2] for x in q], tried=[x[4] for x in q], code=l)
        if q[0][2] == 0:
            tab, pair = {}, {}
            for a, b, c, d, e in t:
                tab.setdefault((tuple(sorted((l[a], l[b], l[c]))), l[d]), {})[l[e]] = 1
            for a, b, n in p:
                pair.setdefault(tuple(sorted((l[a], l[b]))), {})[int(n)] = 1
            g = grow(tab, pair, [l[x] for x in start], K, 1500, 0)
            r.update(rules=len(tab), unclosable=g["unclosable"], off_rule=g["off_rule"], balls=g["balls"], sixes_per_text=g["sixes_per_text"])
        out.append(r)
        print({k: v for k, v in r.items() if k not in ("balls", "code")}, np.round(r.get("balls", [0])[1:6]), flush=True)
    json.dump(out, open("../data/toe_pass13138_alphabet.json", "w"), indent=1)
