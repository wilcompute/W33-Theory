"""Pass 13143a: can space grow for free?  Birth: text u splits along a closed loop of its partners.  Rule for zero discomfort (proved in the
paper): the loop has 5 or 6 texts, each tied to u by a pair with 6 families cut into 3 + 3, and every loop pair has 5 families.
So u needs at least five 6-partners.  Here: every loop up to length 7 around every kind of place, exact cost of the birth; free deaths; how many
free deaths fit into one world, and whether births become free afterwards."""
import json
from itertools import combinations

import numpy as np
from toe_pass13140_cell import torus
from toe_pass13140_defect import World, f


def star(W, v):
    return [t for t in {t for e, x in W.e.items() if v in e for t in x}] if not hasattr(W, "nb") else None


def around(W, u, partners):
    st = set()
    for w in partners[u]:
        st |= W.e.get((min(u, w), max(u, w)), set())
    return st


def part(W):
    p = {}
    for a, b in W.e:
        p.setdefault(a, set()).add(b)
        p.setdefault(b, set()).add(a)
    return p


def births(W, u, P, longest=7):
    """all splits of u: list of (cost, loop length)"""
    st = around(W, u, P)
    tri = [tuple(x for x in t if x != u) for t in st]
    nb = {}
    side = {}
    for t in tri:
        for a, b in combinations(t, 2):
            nb.setdefault(a, set()).add(b)
            nb.setdefault(b, set()).add(a)
            side.setdefault((min(a, b), max(a, b)), []).append(t)
    D = lambda a, b: len(W.e[(min(a, b), max(a, b))])
    ring = {}
    for a in nb:  # partners of a in cyclic order around the pair (u, a)
        r = [min(nb[a])]
        while True:
            c = [x for x in nb[a] if x in nb[r[-1]] and tuple(sorted((a, x, r[-1]))) in {tuple(sorted(t)) for t in side[(min(a, r[-1]), max(a, r[-1]))]} and x not in r[-2:]]
            c = [x for x in c if len(r) == 1 or x != r[-2]]
            if len(r) > 2 and r[0] in c:
                break
            r.append(c[0])
        ring[a] = r
    out = []
    ed = lambda a, b: (min(a, b), max(a, b))

    def close(path):
        L = len(path)
        cost = f(L)
        for i, a in enumerate(path):
            r = ring[a]
            k = (r.index(path[(i + 1) % L]) - r.index(path[i - 1])) % len(r)
            d = len(r)
            cost += f(k + 2) + f(d - k + 2) - f(d)
            b = path[(i + 1) % L]
            cost += f(D(a, b) + 1) - f(D(a, b))
        out.append((cost, L))

    def go(path):
        for x in nb[path[-1]]:
            if x == path[0] and len(path) >= 4 and path[1] < path[-1]:
                close(path)
            elif x > path[0] and x not in path and len(path) < longest:
                go(path + [x])

    for a in nb:
        go([a])
    return out


def deaths(W, v, P):
    """cost of absorbing v into each partner"""
    st = around(W, v, P)
    out = []
    for w in P[v]:
        lw = {x for t in st if w in t for x in t} - {v, w}
        if any((min(w, x), max(w, x)) in W.e for x in P[v] - lw - {w}):
            continue
        new = [tuple(sorted((*(x for x in t if x != v), w))) for t in st if w not in t]
        E = W.E
        d = {}
        for t in st:
            for e in combinations(t, 2):
                d[e] = d.get(e, 0) - 1
        for t in new:
            for e in combinations(t, 2):
                d[e] = d.get(e, 0) + 1
        c = sum(f(len(W.e.get(e, ())) + k) - f(len(W.e.get(e, ()))) for e, k in d.items() if k)
        out.append((c, w, st, new))
    return out


if __name__ == "__main__":
    out = {}
    for pat in ("A15", "Z"):
        T, X, A = torus(pat, 4)
        W = World(T, 1)
        P = part(W)
        k = len(X) // 64
        rec = dict(births={}, deaths={})
        for v in range(k):
            u = v + k * 21
            b = births(W, u, P)
            c = min(b)[0]
            rec["births"][v] = [len(P[u]), c, sum(x[0] == c for x in b), len(b)]
            d = [x[0] for x in deaths(W, u, P)]
            rec["deaths"][v] = [len(P[u]), min(d), d.count(min(d))]
        print(pat, "births: partners, cheapest, ways, loops tried", rec["births"], "\n   deaths", rec["deaths"], flush=True)
        r = np.random.default_rng(3)
        runs = []
        for s in range(3 if pat == "Z" else 0):
            W = World(T, 1)
            n, big = len(X), []
            while True:
                P = part(W)
                free = [(v, x) for v in P for x in deaths(W, v, P) if x[0] == 0] if n == len(X) or n % 1 == 0 else free
                if not free:
                    break
                v, x = free[int(r.integers(len(free)))]
                for t in x[2]:
                    W.sub(t)
                for t in x[3]:
                    W.add(t)
                n -= 1
            P = part(W)
            z = {}
            for v in P:
                z[len(P[v])] = z.get(len(P[v]), 0) + 1
            fb = sum(1 for v in P if len(P[v]) >= 20 and min(births(W, v, P, 6))[0] == 0)
            runs.append(dict(start=len(X), end=n, discomfort=sum(f(len(x)) for x in W.e.values()), partners={str(a): b for a, b in sorted(z.items())}, free_births_after=fb))
            print("   free deaths until none is left", runs[-1], flush=True)
        rec["shrink"] = runs
        out[pat] = rec
        json.dump(out, open("../data/toe_pass13143_expand.json", "w"), indent=1)
