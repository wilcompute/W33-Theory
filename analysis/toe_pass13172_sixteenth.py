"""Pass 13172 A: from bricks to particles.  Exchange = place+place+way = one three-fermion composite q.
 all additive conserved numbers of H={Q,Q+}: numbers a_i on places, c-a_i-a_j on ways (then every term of Q carries c). 6 of them for five places.
 (1) with all places alike: a=-3, way=+1, q=-5: does the composite q carry the anomaly (linear, cubic) of the 15 fermions?  (2) B-L, B, L: which are conserved?  (3) proton: scale from lifetime."""
import json
from fractions import Fraction as F
from itertools import combinations
import sympy as S
E = list(combinations(range(5), 2)); col = lambda *p: sum(i < 3 for i in p)
def ways(a, c): return [c - a[i] - a[j] for i, j in E]
rows = []
for n in range(3, 9):   # one number for places x, ways y, SU(n)^2 U(1) free of anomaly: x + (n-2) y = 0
    y = F(1); x = -(n - 2) * y; w = n * (n - 1) // 2; q = 2 * x + y; lin = n * x + w * y; cub = n * x ** 3 + w * y ** 3; rows.append(dict(places=n, place=str(x), way=str(y), composite=str(q), linear=str(lin), cubic=str(cub), matches=bool(lin == q and cub == q ** 3)))
    print(rows[-1])
BL_p = [F(-1, 3)] * 3 + [F(-1)] * 2; want = lambda i, j: {2: F(-1, 3), 1: F(1, 3), 0: F(1)}[col(i, j)]
def solve(p, w):
    c = {w(i, j) + p[i] + p[j] for i, j in E}; return [str(x) for x in sorted(c)]
q = dict(B_minus_L=solve(BL_p, want), B=solve([F(-1, 3)] * 3 + [F(0)] * 2, lambda i, j: {2: F(-1, 3), 1: F(1, 3), 0: F(0)}[col(i, j)]), L=solve([F(0)] * 3 + [F(1)] * 2, lambda i, j: {2: F(0), 1: F(0), 0: F(-1)}[col(i, j)]))
print("values of c needed (one value: conserved):", q)
# proton: strength 1/M^2, width ~ (alpha-free) mp^5/M^4 * known matrix element; scaled from tau = 1e35 y at g^2/M^2 with 1/alpha=25, M=1e16
tau = 2.4e34; M = 1e16 * (tau / 1.0e35) ** .25 / (4 * 3.14159 / 25) ** .5; print("scale M for four-fermion strength 1/M^2 (GeV): %.2g" % M)
json.dump(dict(rows=rows, charges=q, scale=M), open("../data/toe_pass13172_sixteenth.json", "w"), indent=1)
