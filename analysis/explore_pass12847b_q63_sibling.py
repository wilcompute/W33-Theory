r"""Pass 12847b -- the rank-3 sibling Q(6,3) from the T_{3,3,4} reduction at p=3 (group order |Omega(7,3)| = 4585351680).
Point stabiliser order; opposite points (expect 243 = 3^5); two-point stabiliser order (expect 51840 = |W(E6)|) and its
derived subgroup (expect 25920); suborbits of the two-point stabiliser on the 243 opposite points (expect 1+80+72+90, the
nonzero vectors of the E6-mod-3 quotient V/R by quadratic value): the same 'translations x point group' pattern as Q(4,3),
with B3 replaced by W(E6).
"""
import json, os, itertools
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12846c_radical_family.py")).read()
exec(src.split("def analyse")[0])
A = T(3, 3, 4); p = 3; n = len(A)
R = nullspace(A, p); Rv = [np.array(r) for r in R]
drop = [next(i for i in range(n) if Rv[0][i])]; keep = [i for i in range(n) if i not in drop]
def red(v):
    v = np.array(v) % p
    r, d = Rv[0], drop[0]
    if v[d]: v = (v - v[d] * pow(int(r[d]), -1, p) * r) % p
    return v
refl = []
for i in range(n):
    M = np.eye(n, dtype=np.int64)
    for j in range(n): M[i, j] = (M[i, j] - A[j][i]) % p
    refl.append(M)
d = len(keep)
pts = [v for v in itertools.product(range(p), repeat=d) if any(v) and next(x for x in v if x) == 1]
pidx = {v: i for i, v in enumerate(pts)}
def lift(v): w = np.zeros(n, dtype=np.int64); w[keep] = v; return w
def normp(w):
    w = red(w)[keep]; f = next(x for x in w if x); return tuple(int(x) for x in (w * pow(int(f), -1, p)) % p)
G = PermutationGroup([Permutation([pidx[normp(M @ lift(v))] for v in pts]) for M in refl])
Af = np.array(A)
def Bf(a, b): return int(lift(a) @ Af @ lift(b)) % p
def Qf(w): return int(sum(w[i] * w[i] for i in range(n)) + sum(A[i][j] * w[i] * w[j] for i in range(n) for j in range(i + 1, n))) % p
sing = [i for i, v in enumerate(pts) if Qf(lift(v)) == 0]
x = sing[0]
Gx = G.stabilizer(x)
opp = [i for i in sing if Bf(pts[i], pts[x]) != 0]
res = dict(group_order=int(G.order()), singular_points=len(sing), point_stabiliser_order=int(Gx.order()), opposite_points=len(opp))
y = opp[0]
Gxy = Gx.stabilizer(y)
res["two_point_stabiliser_order"] = int(Gxy.order())
res["two_point_stabiliser_derived_order"] = int(Gxy.derived_subgroup().order())
orbs = Gxy.orbits()
oppset = set(opp)
sub = sorted(len(o) for o in orbs if next(iter(o)) in oppset)
res["suborbits_on_opposite_points"] = sub
res["opposite_orbit_transitive"] = len(Gx.orbit(y)) == len(opp)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12847b_q63_sibling.json"), "w"), indent=1)
