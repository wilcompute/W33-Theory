"""Pass 13139d: can worlds invent an alphabet for space by themselves?  Start: K letters, NO rules.  A rule is made up at random the first
time it is needed: (letters of three parents, letter behind) -> letter of the child; (two letters) -> 5 or 6 families.
Both ways must fit: if behind b the child is c, then behind c the child is b.  Growth stops at the first contradiction.
Then a few of the rules in use are forgotten and the world tries again; it keeps the change if it grows at least as far.
Success: SIZE texts without contradiction and not closed."""
import json
import sys
import time
from itertools import combinations
from multiprocessing import Pool

import numpy as np


def grow(rule, deg, K, size, r, start):
    F, cnt, at, L = {}, {}, {}, []
    link = []
    used = []

    def limit(a, b):
        k = (L[a], L[b]) if L[a] <= L[b] else (L[b], L[a])
        if k not in deg:
            deg[k] = 5 + int(r.random() < 0.3)
        return deg[k]

    def ask(f, back):
        k = (tuple(sorted(L[x] for x in f)), L[back])
        used.append(k)
        return rule.get(k), k

    def tet(v):
        """add family v; False if a face contradicts the rules"""
        for f in combinations(v, 3):
            es = list(combinations(f, 2))
            if f in F:
                new = next(x for x in v if x not in f)
                a, k = ask(f, F[f])
                b, k2 = ask(f, new)
                if a is None and b is None:
                    rule[k], rule[k2] = L[new], L[F[f]]
                elif a != L[new] or b != L[F[f]]:
                    return False
                del F[f]
                for e in es:
                    at[e].discard(f)
            else:
                F[f] = next(x for x in v if x not in f)
                for e in es:
                    at.setdefault(e, set()).add(f)
        for e in combinations(v, 2):
            cnt[e] = cnt.get(e, 0) + 1
            link[e[0]].add(e[1])
            link[e[1]].add(e[0])
        return True

    L += start
    link += [set() for _ in range(4)]
    tet((0, 1, 2, 3))
    todo = list(combinations(range(4), 2))
    while len(L) < size:
        if not F:
            return len(L), "closed", used, None
        while todo:
            e = todo.pop()
            fs = list(at.get(e, ()))
            if len(fs) != 2 or cnt[e] < limit(*e) - 1:
                continue
            if cnt[e] > limit(*e) - 1:
                return len(L), "crack", used, None
            p, q = [next(x for x in f if x not in e) for f in fs]
            v = tuple(sorted((*e, p, q)))
            if q in link[p] and (sum(f not in F for f in combinations(v, 3)) > 1 or not at.get((min(p, q), max(p, q)))):
                continue
            if any(cnt.get(x, 0) + 1 > limit(*x) for x in combinations(v, 2)) or not tet(v):
                return len(L), "crack", used, None
            todo += list(combinations(v, 2))
        f = next((f for f in F if all(cnt[e] + 1 <= limit(*e) - 1 for e in combinations(f, 2))), None)
        if f is None:
            return len(L), "stuck", used, None
        a, k = ask(f, F[f])
        if a is None:
            a = int(r.integers(K))
        c = len(L)
        L.append(a)
        link.append(set())
        if not tet((*f, c)):
            return c, "crack", used, None
        todo += list(combinations((*f, c), 2))
    return len(L), "flat?", used, (cnt, link, L, at)


def shape(link, cnt):
    from collections import Counter

    out = []
    for s in range(3):
        seen, fr, g = {s}, {s}, []
        for _ in range(4):
            fr = {y for x in fr for y in link[x]} - seen
            seen |= fr
            g.append(len(seen))
        out.append(g)
    six = Counter()
    for (a, b), k in cnt.items():
        if a < 60 and k == 6:
            six[a] += 1
    return np.mean(out, 0).round(1).tolist(), dict(Counter(six.get(a, 0) for a in range(60)))


def search(a):
    K, size, secs, seed, base = a
    r = np.random.default_rng([K, seed, base])
    t0, found, tries, best, closed, crumpled = time.time(), [], 0, 0, 0, 0
    while time.time() - t0 < secs:
        rule, deg = {}, {}
        start = [int(x) for x in r.integers(0, K, 4)]
        n = 0
        for it in range(1500):
            R2, D2 = dict(rule), dict(deg)
            if it:
                u = list(dict.fromkeys(used[-30:] if r.random() < 0.7 else used))
                for k in r.permutation(len(u))[: 1 + r.poisson(1.5)]:
                    c = R2.pop(u[k], None)
                    if c is not None:
                        R2.pop((u[k][0], c), None)
                if r.random() < 0.3 and D2:
                    D2.pop(list(D2)[r.integers(len(D2))])
            tries += 1
            m, how, us, W = grow(R2, D2, K, size, r, start)
            if how == "closed":
                closed += 1
                m = 0
            if m >= n:
                n, rule, deg, used = m, R2, D2, us
            best = max(best, n)
            if how == "flat?":
                g, six = shape(W[1], W[0])
                keys = set(us)
                left = sum(1 for e, x in W[3].items() if len(x) == 2 and W[0][e] >= D2[tuple(sorted((W[2][e[0]], W[2][e[1]])))] - 1)
                crumpled += 1
                if not (120 < g[2] < 230) or left > 0.02 * size:
                    break
                n2, how2, us2, W2 = grow(dict(R2), dict(D2), K, 6 * size, r, start)  # does it go on?
                g2, _ = shape(W2[1], W2[0]) if how2 == "flat?" else (None, None)
                found.append(dict(letters_used=len(set(W[2])), rules=len(keys), goes_on=[n2, how2], balls_large=g2, left=left, table=[[list(k[0]), k[1], v] for k, v in sorted(R2.items()) if k in keys], pairs=[[*k, v] for k, v in sorted(D2.items())], start=start, balls=g, sixes=six, tries=it, letters=np.bincount(W[2], minlength=K).tolist()))
                break
            if time.time() - t0 > secs:
                break
    return dict(K=K, seed=seed, tries=tries, best=best, closed=closed, grown=crumpled, found=found)


if __name__ == "__main__":
    size, secs = int(sys.argv[1]), float(sys.argv[2])
    second = len(sys.argv) > 3  # an independent second search
    J = ((2, 0), (3, 0), (4, 0), (4, 1), (5, 0), (5, 1)) if second else ((2, 0), (3, 0), (3, 1), (4, 0), (5, 0), (6, 0))
    A = [(K, size, secs, s, 139 if second else 39) for K, s in J]
    with Pool(6) as p:
        R = p.map(search, A, chunksize=1)
    json.dump(R, open(f"../data/toe_pass13139_invent{2 if second else ''}.json", "w"), indent=1)
    for x in R:
        print({k: v for k, v in x.items() if k != "found"}, "found", len(x["found"]), [{k: v for k, v in y.items() if k not in ("table", "pairs")} for y in x["found"][:4]], flush=True)
