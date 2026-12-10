r"""Pass 12827c -- broader search for the c = 23/11 complement of SU(6)_5 (heterotic budget 18 - 175/11).
Pieces (unitary, current-free cosets):
  Virasoro minimal  c = 1 - 6/(m(m+1)),  m >= 3
  W_N minimal       SU(N)_k x SU(N)_1 / SU(N)_{k+1}:  c = (N-1)[1 - N(N+1)/((k+N)(k+N+1))],  N = 2..12, k >= 1
  SU(N)_k parafermions  SU(N)_k / U(1)^{N-1}:  c = k(N^2-1)/(k+N) - (N-1),  N = 2..12, k >= 2
Search sums of up to four pieces equal to 23/11 (meet in the middle), with positive controls.
"""
import json, os
from fractions import Fraction as F
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
T = F(23, 11)
P = [("Vir(m=%d)" % m, 1 - F(6, m * (m + 1))) for m in range(3, 400)]
for N in range(2, 13):
    for k in range(1, 300):
        P.append(("W%d(k=%d)" % (N, k), (N - 1) * (1 - F(N * (N + 1), (k + N) * (k + N + 1)))))
        if k >= 2: P.append(("PF SU(%d)_%d" % (N, k), F(k * (N * N - 1), k + N) - (N - 1)))
P = [x for x in P if 0 < x[1] <= T]
def search(target):
    two = defaultdict(list)
    for i in range(len(P)):
        two[P[i][1]].append((i,))
        for j in range(i, len(P)):
            c = P[i][1] + P[j][1]
            if c <= target: two[c].append((i, j))
    out = []
    for c1, xs in two.items():
        if c1 == target: out.append([P[k][0] for k in xs[0]])
        if target - c1 in two: out.append(sorted([P[k][0] for k in xs[0] + two[target - c1][0]]))
    uniq = []
    for o in out:
        if o not in uniq: uniq.append(o)
    return uniq
res = dict(n_pieces=len(P), control_c1=search(F(1))[:2], control_8_5=search(F(8, 5))[:2])
sol = search(T)
res["solutions_23_11"] = sol[:30]; res["n_solutions"] = len(sol)
print(json.dumps(res, indent=1)[:4000])
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12827_coset_search.json"), "w"), indent=1)
