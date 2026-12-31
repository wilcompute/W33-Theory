"""Pass 13175 B: which second height?  Third kind = 3x3 table H (rows: left SU(3), columns: right SU(3)); arrow (i,j) = one entry.  Heights of up to three families.
 (1) law left, counted with ALL generators (13174 counted mirrors and charges only).  (2) energy of the carriers' sea 3 sum f(g m) for every arrangement, sum of squares fixed.
 matter with conserved family phase: each family sees only its own height -> same for all arrangements."""
import json
from itertools import product
import numpy as np
def gm():
    G = []
    for i in range(3):
        for j in range(i + 1, 3): a = np.zeros((3, 3), complex); a[i, j] = a[j, i] = 1; b = np.zeros((3, 3), complex); b[i, j] = -1j; b[j, i] = 1j; G += [a / 2, b / 2]
    return G + [np.diag([1, -1, 0]) / 2 + 0j, np.diag([1, 1, -2]) / np.sqrt(12) + 0j]
T = gm(); k = np.linspace(0, 1, 1501); f = lambda M: np.trapezoid(k ** 2 * (np.sqrt(k ** 2 + M * M) - k), k)
def e(i, j): m = np.zeros((3, 3), complex); m[i, j] = 1; return m
def masses(Hs):
    V = np.array([np.concatenate([(t @ h).ravel() for h in Hs]) for t in T] + [np.concatenate([(-h @ t).ravel() for h in Hs]) for t in T]); return np.linalg.eigvalsh((V.conj() @ V.T).real)
def left(Hs): return int((masses(Hs) < 1e-9).sum()) + 8            # + colour
NAME = {15: "SU(3)xSU(2)xSU(2)xU(1)", 12: "SU(3)xSU(2)xU(1)", 10: "SU(3)xU(1)xU(1)", 11: "SU(3)xSU(2)", 9: "SU(3)xU(1)", 8: "SU(3)", 13: "13"}
res = dict(same_field={"same row": left([e(0, 0) + e(0, 1)]), "other row and column": left([e(0, 0) + .7 * e(1, 1)])}, two_families={"same arrow": left([e(0, 0), e(0, 0)]), "same row": left([e(0, 0), e(0, 1)]), "other row and column": left([e(0, 0), e(1, 1)])}); print(res)
C = {}
for a in product(range(3), repeat=6):
    if a[:2] != (0, 0): continue
    Hs = [e(a[0], a[1]), e(a[2], a[3]), e(a[4], a[5])]; m = np.sqrt(np.maximum(masses(Hs), 0) / 3); key = tuple(np.round(m, 5)); C.setdefault(key, [0, left(Hs), Hs]); C[key][0] += 1
rows = []
for m, (n, d, Hs) in C.items(): rows.append(dict(ways=n, left=d, name=NAME.get(d, str(d)), arrows=[[int(x) for x in np.argwhere(h)[0]] for h in Hs], energy={str(s): float(3 * sum(f(s * x) for x in m)) for s in (.3, 1., 3.)}))
rows.sort(key=lambda r: r["energy"]["1.0"]); [print(r) for r in rows]; json.dump(dict(count=res, three=rows), open("../data/toe_pass13175_stabil.json", "w"), indent=1)
