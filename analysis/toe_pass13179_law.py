"""Pass 13179 A: the survival rule as an honest law of motion, entangled copies included.  N identical carriers (bosons), each with a left, a right and a family label of 3 values.
 Law = mean over pairs of swaps and mean over triples of 'all three families different':  E = -al(s_L+s_R) + ga s_F + ka a_F,  s = swap, a = antisymmetric projector of three families.  (pair repulsion in family, no state holds three families)
 All terms are class sums of S_N, so every eigenvalue is known exactly: one per triple of Young diagrams (<=3 rows) with non-zero Kronecker number.  Nothing is assumed about product states.
 product energies: one height -2al+ga ; two heights -1.5al+ga/2 ; three heights -4/3al+ga/3+ka/27  =>  two heights win for ga>al, ka>4.5(ga-al)."""
import json, sys
from fractions import Fraction as Fr
from functools import lru_cache
from math import factorial
from collections import Counter
def parts(n, m=None):
    m = m or n
    if n == 0: yield (); return
    for k in range(min(n, m), 0, -1):
        for r in parts(n - k, k): yield (k,) + r
@lru_cache(None)
def chi(l, c):                                          # Murnaghan-Nakayama with beta numbers
    if not c: return 1
    k, s = c[0], 0; n = len(l); b = [l[i] + n - 1 - i for i in range(n)]
    for i in range(n):
        x = b[i] - k
        if x >= 0 and x not in b:
            g = sum(x < y < b[i] for y in b); nb = sorted([y for j, y in enumerate(b) if j != i] + [x], reverse=True); s += (-1) ** g * chi(tuple(nb[j] - (n - 1 - j) for j in range(n)), c[1:])
    return s
def zc(c):
    z = 1
    for k, m in Counter(c).items(): z *= k ** m * factorial(m)
    return z
def level(N):
    C = list(parts(N)); P = [p + (0,) * (3 - len(p)) for p in C if len(p) <= 3]; w = [Fr(1, zc(c)) for c in C]; X = {p: [chi(p, c) for c in C] for p in P}; one = C.index((1,) * N); two = C.index((2,) + (1,) * (N - 2)); tr = C.index((3,) + (1,) * (N - 3)) if N > 2 else None
    s = {p: Fr(X[p][two], X[p][one]) for p in P}; a = {p: (1 - 3 * s[p] + 2 * Fr(X[p][tr], X[p][one])) / 6 if N > 2 else Fr(0) for p in P}; T = []
    for i, p in enumerate(P):
        for q in P[i:]:
            pq = [x * y * v for x, y, v in zip(X[p], X[q], w)]
            for r in P:
                if sum(x * y for x, y in zip(pq, X[r])): T.append((p, q, r))
    return s, a, T
if __name__ == "__main__":
    out = []
    for N in range(2, int(sys.argv[1]) + 1 if len(sys.argv) > 1 else 15):
        s, a, T = level(N); viol = [t for t in T if s[t[0]] + s[t[1]] > 1 + s[t[2]]]; want = ((N, 0, 0), ((N + 1) // 2, N // 2, 0), ((N + 1) // 2, N // 2, 0)); row = dict(N=N, triples=len(T), bound_broken=len(viol), ground={})
        for ga, ka in ((Fr(1, 2), 9), (Fr(3, 2), 1), (Fr(3, 2), 9), (Fr(2), 9), (Fr(3), 18), (Fr(6), 60)):
            E = sorted((-(s[p] + s[q]) + ga * s[r] + ka * a[r], (p, q, r)) for p, q, r in T); g = [t for e, t in E if e == E[0][0]]; row["ground"][f"{ga},{ka}"] = dict(state=[str(t) for t in g], two_heights=g == [want], energy=float(E[0][0]), gap_times_N=float((E[1][0] - E[0][0]) * N))
        out.append(row); print(N, len(T), "bound broken", len(viol), {k: (v["state"][0], v["two_heights"], round(v["energy"], 3), round(v["gap_times_N"], 2)) for k, v in row["ground"].items()}, flush=True)
    json.dump(out, open("../data/toe_pass13179_law.json", "w"), indent=1)
