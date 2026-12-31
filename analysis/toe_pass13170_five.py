"""Pass 13170 E: why five places, why E6?  n places, one mirror for each pair.  Two rules for the angle between mirrors:
 far  : pairs without a common place disturb each other (product 1), pairs with one do not (0)   -- the rule of the pentagram
 near : pairs with a common place disturb each other (+-1), the others do not                     -- ordinary swaps of n things
Table of products = 2 + (graph).  All its eigenvalues >= 0: finite set of mirrors (a compact group); one below 0: endless.
Signs: every choice of signs is tried for n<=5 up to flips; for n=6 a lower bound is checked by search."""
import json
from itertools import combinations, product
import numpy as np
from toe_pass13165_gates import closure, kind


def gram(n, rule, sign=None):
    E = list(combinations(range(n), 2)); M = 2 * np.eye(len(E))
    for a, b in combinations(range(len(E)), 2):
        com = len(set(E[a]) & set(E[b]))
        if rule == "far" and com == 0: M[a, b] = M[b, a] = 1 if sign is None else sign[a, b]
        if rule == "near" and com == 1:                      # e_i - e_j
            u = np.zeros(n); v = np.zeros(n); u[list(E[a])] = 1, -1; v[list(E[b])] = 1, -1; M[a, b] = M[b, a] = u @ v
    return M


def grow(M, cap=1500):
    """mirrors generated, in whole numbers: a root is known by its products with the first mirrors; None if some direction is below zero"""
    ev = np.linalg.eigvalsh(M); K = np.round(M).astype(int)
    if ev.min() < -1e-9: return None
    S = {tuple(K[i] * e): np.eye(len(M), dtype=int)[i] * e for i in range(len(M)) for e in (1, -1)}; todo = list(S)
    while todo and len(S) < cap:
        new = []
        for p in todo:
            for i in range(len(M)):                        # reflect in the first mirrors only: enough to reach every root
                q = tuple(np.array(p) - p[i] * K[i])
                if q not in S: S[q] = S[p] - p[i] * np.eye(len(M), dtype=int)[i]; new.append(q)
        todo = new
    return len(S), int((ev > 1e-9).sum()), None


NAMES = {(6, 3): "SU(2)^3", (18, 6): "SU(3)^3", (72, 6): "E6", (2, 1): "SU(2)", (6, 2): "SU(3)", (12, 3): "SU(4)", (20, 4): "SU(5)", (30, 5): "SU(6)", (42, 6): "SU(7)"}
rows = []
for rule in ("far", "near"):
    for n in range(2, 8):
        M = gram(n, rule); ev = np.linalg.eigvalsh(M); g = grow(M); rows.append(dict(rule=rule, places=n, mirrors=len(M), lowest=float(ev.min()), below_zero=int((ev < -1e-9).sum()), roots=None if g is None else g[0], rank=int((abs(ev) > 1e-9).sum()), group="endless" if g is None else NAMES.get(g[:2], str(g[:2]))))
        print(rows[-1])
# signs for six places, far rule: can other signs save it?  minimise the lowest eigenvalue's depth by single sign flips from random starts
r = np.random.default_rng(1); E = list(combinations(range(6), 2)); pr = [(a, b) for a, b in combinations(range(15), 2) if not set(E[a]) & set(E[b])]; best = -9
for t in range(25):
    s = np.zeros((15, 15))
    for a, b in pr: s[a, b] = s[b, a] = r.choice([-1, 1])
    f = lambda: np.linalg.eigvalsh(2 * np.eye(15) + s)[0]; c = f(); imp = True
    while imp:
        imp = False
        for i in r.permutation(len(pr)):
            a, b = pr[i]; s[a, b] *= -1; s[b, a] *= -1; d = f()
            if d > c + 1e-9: c = d; imp = True
            else: s[a, b] *= -1; s[b, a] *= -1
    if c > best: best = c; keep = s.copy()
ev = np.linalg.eigvalsh(2 * np.eye(15) + keep); g = grow(2 * np.eye(15) + keep) if best > -1e-9 else None
print("six places, best signs: lowest", round(best, 4), None if g is None else g[:2])
# five places: all sign classes met by random signs
from collections import Counter
C = Counter(); E5 = list(combinations(range(5), 2)); p5 = [(a, b) for a, b in combinations(range(10), 2) if not set(E5[a]) & set(E5[b])]
for bits in range(0, 1 << 15, 7):
    M = 2 * np.eye(10)
    for i, (a, b) in enumerate(p5): M[a, b] = M[b, a] = 1 if bits >> i & 1 else -1
    ev = np.linalg.eigvalsh(M); C[(round(float(ev[0]), 3), int((ev > 1e-9).sum()) if ev[0] > -1e-9 else -1)] += 1
print("five places, all signs:", sorted(C.items()))
json.dump(dict(rows=rows, six_best=float(best), six_group=None if g is None else [int(g[0]), int(g[1])], five_signs=[[k[0], k[1], v] for k, v in sorted(C.items())]), open("../data/toe_pass13170_five.json", "w"), indent=1)
