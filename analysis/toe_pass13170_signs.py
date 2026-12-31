"""Pass 13170 E2: six places, far rule, EVERY choice of signs.  Step 1: all 2^15 signs for five places; the ones without a direction below zero are exactly the
512 = 2^9 flips of 'all plus'.  Step 2: six places contain six times five places, so each of these must be a flip of all plus: linear equations over two numbers for the
45 signs.  Step 3: try every solution (up to flips)."""
import json
from itertools import combinations, product
import numpy as np
E5 = list(combinations(range(5), 2)); p5 = [(a, b) for a, b in combinations(range(10), 2) if not set(E5[a]) & set(E5[b])]
bits = ((np.arange(1 << 15)[:, None] >> np.arange(15)) & 1); M = np.tile(2 * np.eye(10), (1 << 15, 1, 1))
for i, (a, b) in enumerate(p5): M[:, a, b] = M[:, b, a] = 1 - 2 * bits[:, i]
good = np.linalg.eigvalsh(M)[:, 0] > -1e-9
fl = {tuple(((np.array([f >> a & 1 for a, _ in p5]) + np.array([f >> b & 1 for _, b in p5])) % 2)) for f in range(1024)}
assert good.sum() == len(fl) and {tuple(b) for b in bits[good]} == fl
E6 = list(combinations(range(6), 2)); p6 = [(a, b) for a, b in combinations(range(15), 2) if not set(E6[a]) & set(E6[b])]; col = {p: i for i, p in enumerate(p6)}


def cycles(vs):
    """fundamental cycles of the graph on the pairs inside the places vs"""
    V = [i for i, e in enumerate(E6) if set(e) <= set(vs)]; par = {V[0]: None}; q = [V[0]]; tree = set(); out = []
    for a in q:
        for b in V:
            k = tuple(sorted((a, b)))
            if k in col and b not in par: par[b] = a; q.append(b); tree.add(k)
    def up(a):
        r = set()
        while par[a] is not None: r ^= {tuple(sorted((a, par[a])))}; a = par[a]
        return r
    for k in p6:
        if k[0] in par and k[1] in par and k not in tree: out.append(up(k[0]) ^ up(k[1]) ^ {k})
    return out


def rank2(rows):
    piv = {}
    for r in rows:
        x = sum(1 << col[k] for k in r)
        while x:
            h = x.bit_length() - 1
            if h not in piv: piv[h] = x; break
            x ^= piv[h]
    return len(piv)


inner = [c for v in range(6) for c in cycles([u for u in range(6) if u != v])]; every = cycles(range(6)); a, b = rank2(inner), rank2(every); res = dict(good_signs_five=int(good.sum()), cycles_from_fives=a, all_cycles=b, free_signs=b - a)
# all sign patterns that respect every inner cycle: null space over two numbers, divided by flips
R = [sum(1 << col[k] for k in c) for c in inner]; n = len(p6); B = []; rows = []
for x in R:
    for r in rows: x = min(x, x ^ r)
    if x: rows = [min(r, r ^ x) for r in rows] + [x]
piv = [r.bit_length() - 1 for r in rows]; assert len(set(piv)) == len(rows)
for f in range(n):
    if f in piv: continue
    v = 1 << f
    for r, p in zip(rows, piv):
        if r >> f & 1: v |= 1 << p
    assert all(bin(v & r).count("1") % 2 == 0 for r in R); B.append(v)
flips = [sum(1 << col[k] for k in p6 if a in k) for a in range(15)]; span = []; ext = []
def red(x):
    for r in sorted(span, reverse=True): x = min(x, x ^ r)
    return x
for v in flips:
    x = red(v)
    if x: span.append(x)
for v in B:
    x = red(v)
    if x: span.append(x); ext.append(v)
assert len(ext) == b - a
low = []
for c in product((0, 1), repeat=len(ext)):
    v = 0
    for t, e in zip(c, ext): v ^= e * t
    M = 2 * np.eye(15)
    for k, j in col.items(): M[k] = M[k[::-1]] = 1 - 2 * (v >> j & 1)
    low.append(float(np.linalg.eigvalsh(M)[0]))
res["patterns_tried"] = len(low); res["best_lowest"] = max(low); json.dump(res, open("../data/toe_pass13170_signs.json", "w"), indent=1); print(res, sorted({round(x, 3) for x in low}))
