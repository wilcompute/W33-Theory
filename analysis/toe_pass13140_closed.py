"""Pass 13140f: worlds that close on themselves.  Four and five letter rule tables found by chance in 13139, grown until no open trio is
left.  Checks: closed (every trio in two families, Euler number 0); a sphere (built family by family, each glued along a disc);
exact symmetry group (images of one marked family under full symmetries); the 120 centres form the 600-cell."""
import json
import sys
from collections import Counter
from itertools import combinations, permutations
from multiprocessing import Pool

import numpy as np
from toe_pass13139_invent import grow

FLAT = 2 * np.pi / np.arccos(1 / 3)


def families(link, cnt, n):
    """all sets of four mutual partners; the true families are those whose pair counts fit"""
    T = []
    for a in range(n):
        A = {b for b in link[a] if b > a}
        for b in A:
            for c, d in combinations(sorted(x for x in A & link[b] if x > b), 2):
                if d in link[c]:
                    T.append((a, b, c, d))
    return T


def sphere(T):
    """greedy building: 1 face + new corner, 2 faces + new pair, 3 faces, last one 4 faces -> a 3-sphere"""
    F = {}
    for i, t in enumerate(T):
        for f in combinations(t, 3):
            F.setdefault(f, []).append(i)
    if any(len(x) != 2 for x in F.values()):
        return False
    V, E, G, done = set(), set(), set(), set()

    def put(i):
        t = T[i]
        done.add(i)
        V.update(t)
        E.update(combinations(t, 2))
        G.update(combinations(t, 3))
        for f in combinations(t, 3):
            j = F[f][0] + F[f][1] - i
            if j not in done:
                (first if sum(g in G for g in combinations(T[j], 3)) > 1 else late).append(j)

    first, late = [], []
    put(0)
    idle = 0
    while len(done) < len(T):
        if first:
            j = first.pop()
        elif late and idle <= len(late):
            j = late.pop(0)
        else:
            return False
        if j in done:
            continue
        t = T[j]
        s = [f for f in combinations(t, 3) if f in G]
        if len(s) == 1:
            ok = next(x for x in t if x not in s[0]) not in V
        elif len(s) == 2:
            ok = tuple(sorted(set(s[0]) ^ set(s[1]))) not in E
        else:
            ok = len(s) == 3 or len(done) == len(T) - 1
        if ok:
            idle = 0
            put(j)
        else:
            idle += 1
            late.append(j)
    return True


def symmetries(T, cnt):
    F = {}
    for t in T:
        for f in combinations(t, 3):
            F.setdefault(f, []).append(next(x for x in t if x not in f))
    order, seen, q = [], set(T[0]), [T[0]]  # way to walk to every text
    done = {T[0]}
    for t in q:
        for f in combinations(t, 3):
            a = next(x for x in t if x not in f)
            b = sum(F[f]) - a
            u = tuple(sorted((*f, b)))
            if u not in done:
                done.add(u)
                q.append(u)
                order.append((f, a, b))
    p = lambda a, b: cnt[(a, b) if a < b else (b, a)]
    C = [p(T[0][i], T[0][j]) for i, j in combinations(range(4), 2)]

    def extend(im, depth):
        m = dict(zip(T[0], im))
        for f, a, b in order[:depth]:
            g = tuple(sorted(m[x] for x in f))
            c = sum(F[g]) - m[a]
            if m.setdefault(b, c) != c or any(p(m[x], c) != p(x, b) for x in f):
                return None
        return m

    good = []
    for t in T:
        for s in permutations(t):
            if [p(s[i], s[j]) for i, j in combinations(range(4), 2)] == C and extend(s, 700):
                good.append(s)
    r = np.random.default_rng(3)
    gens = [extend(good[i], None) for i in r.choice(len(good), 6)]
    if any(g is None or len(set(g.values())) != len(g) for g in gens):
        return len(good), None, None
    orb, q = {T[0]}, [T[0]]
    for s in q:
        for g in gens:
            u = tuple(g[x] for x in s)
            if u not in orb:
                orb.add(u)
                q.append(u)
    n = max(max(t) for t in T) + 1
    left, sizes, centres = set(range(n)), [], None
    while left:
        v = left.pop()
        o, q = {v}, [v]
        for a in q:
            for g in gens:
                if g[a] not in o:
                    o.add(g[a])
                    q.append(g[a])
        left -= o
        sizes.append(len(o))
        if len(o) == 120:
            centres = sorted(o)
    return len(good), len(orb), (sorted(sizes), centres)


def cell600(link, c):
    """nearest neighbours among the 120 centres"""
    C, out, best = set(c), {}, None
    for v in c:
        s, fr, k = {v}, {v}, 0
        while True:
            fr = {b for a in fr for b in link[a]} - s
            s |= fr
            k += 1
            if fr & C:
                break
        out[v] = fr & C
        best = k
    e = [(a, b) for a in c for b in out[a] if a < b]
    tri = [(a, b, x) for a, b in e for x in out[a] & out[b] if x > b]
    tet = [(a, b, x, y) for a, b, x in tri for y in out[a] & out[b] & out[x] if y > x]
    five = Counter(p for t in tet for p in combinations(t, 2))
    return dict(steps=best, partners=sorted(set(map(len, out.values()))), pairs=len(e), trios=len(tri), families=len(tet), per_pair=sorted(set(five.values())))


def one(x):
    K, y, times = x
    rule = {(tuple(p), b): c for p, b, c in y["table"]}
    import toe_pass13139_invent as I
    import inspect

    ns = dict(vars(I))
    exec(inspect.getsource(I.grow).replace('"stuck", used, None', '"stuck", used, (cnt, link, L, at, F)'), ns)
    n, how, used, W = ns["grow"](rule, {(a, b): c for a, b, c in y["pairs"]}, K, 14000, np.random.default_rng(1), y["start"])
    if how != "stuck" or W[4]:
        return dict(letters=y["letters_used"], rules=y["rules"], n=n, how=how, times=times)
    cnt, link, L = W[:3]
    T = families(link, cnt, n)
    k = Counter(p for t in T for p in combinations(t, 2))
    assert k == Counter(cnt), "extra sets of four"
    few, order, orb = symmetries(T, cnt)
    out = dict(letters=len(set(L)), rules=len(set(used)), n=n, how="closed", times=times, pairs=len(cnt), families=len(T), euler=n - len(cnt) + 2 * len(T) - len(T), per_pair=6 * len(T) / len(cnt), sphere=sphere(T), letter_counts=np.bincount(L).tolist(), partners={str(a): b for a, b in sorted(Counter(map(len, link)).items())}, symmetry_candidates=few, symmetry=order)
    if orb:
        out["kinds"] = orb[0]
        if orb[1]:
            out["centres"] = cell600(link, orb[1])
    return out


if __name__ == "__main__":
    J = {}
    tally = Counter()
    for nm in ("", "2"):
        for w in json.load(open(f"../data/toe_pass13139_invent{nm}.json")):
            for y in w["found"]:
                k = (y["rules"], w["K"])
                if y["goes_on"][1] in ("flat?", "stuck") and y["rules"] != 12:
                    tally[k] += 1
                    J.setdefault(k, (w["K"], y))
    with Pool(4) as p:
        R = []
        for x in p.imap_unordered(one, [(*J[k], tally[k]) for k in J]):
            R.append(x)
            print(x, flush=True)
            json.dump(R, open("../data/toe_pass13140_closed.json", "w"), indent=1)
