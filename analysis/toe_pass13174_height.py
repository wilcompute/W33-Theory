"""Pass 13174 A2,B2: heights that sit in matter arrows.  Law left = common mirrors at right angles to every filled arrow (roots of the unbroken group; rank = 6 - rank of filled arrows).
 one arrow; two arrows of one copy; one arrow in each of the three copies.  And: which three (one per copy) can meet (sum zero) -- the only term that joins the copies -- and what law do they leave?
 (B2) three heights h_k with fixed sum of squares: energy of the matter sea -2 sum f(y h_k): equal or one big?"""
import json
from collections import Counter
from itertools import product, combinations
import numpy as np
import toe_pass13173_matter as m
from toe_pass13174_meet import A, order, H, kind, Z
law = [m.A[i] for i in sorted(m.four)]; comp = [sorted(m.four).index(i) for c in m.comp for i in c]
def left(F):
    o = [all(abs(np.vdot(f, v)) < 1e-6 for f in F) for v in law]; g = sorted(sum(o[sorted(m.four).index(i)] for i in c) for c in m.comp); names = {0: "-", 1: "SU(2)", 3: "SU(3)"}; return " x ".join(names[x] for x in g[::-1] if x) or "none"
res = dict(one=dict(Counter(left([v]) for v in A[4])), two_same_kind=dict(Counter(left([A[4][i], A[4][j]]) for i, j in combinations(H, 2))), two_any=dict(Counter(left([A[4][i], A[4][j]]) for i, j in combinations(range(27), 2))))
res["one_per_copy_any"] = dict(Counter(left([A[4][i], A[order[1]][j], A[order[2]][k]]) for i, j, k in product(range(27), repeat=3))); res["one_per_copy_same_kind"] = dict(Counter(left([A[4][i], A[order[1]][j], A[order[2]][k]]) for i, j, k in product(H, repeat=3)))
best = None
for f in product(range(6), repeat=2):
    a, b = np.exp(1j * np.pi * f[0] / 3), np.exp(1j * np.pi * f[1] / 3); t = [(i, j, k) for i, j, k in product(range(27), repeat=3) if Z(A[4][i] + a * A[order[1]][j] + b * A[order[2]][k])]
    if best is None or len(t) > len(best): best = t; ph = f
res["meeting_triples"] = len(best); res["phases"] = ph; res["meeting_left"] = dict(Counter(left([A[4][i], A[order[1]][j], A[order[2]][k]]) for i, j, k in best)); res["meeting_same_kind"] = all(kind[i] == kind[j] == kind[k] for i, j, k in best)
k = np.linspace(0, 1, 2001); f = lambda M: np.trapezoid(k ** 2 * (np.sqrt(k ** 2 + M * M) - k), k); sea = {}
for s in (.1, .5, 1., 3.): sea[str(s)] = {n: float(-2 * sum(f(s * x) for x in h)) for n, h in (("equal", np.ones(3) / 3 ** .5), ("two", np.array([1, 1, 0]) / 2 ** .5), ("one", np.array([1., 0, 0])))}
res["sea"] = sea; print(res); json.dump(json.loads(json.dumps(res, default=int)), open("../data/toe_pass13174_height.json", "w"), indent=1)
