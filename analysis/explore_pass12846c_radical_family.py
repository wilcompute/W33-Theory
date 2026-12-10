r"""Pass 12846c -- radical-reduction family of the T_{p,q,r} (E-series) diagrams.
det T_{p,q,r} = pqr(1/p+1/q+1/r-1): E6 = T233 (3), E7 = T234 (2), E8 = T235 (1), E10 = T237 (-1), T334 (-3), T245 (-2), T238 (-2).
For each (diagram, prime p | det) build the reflection action on V/R over F_p, its permutation action on projective points
(Schreier-Sims order), the induced quadratic/bilinear form, and the number of singular (isotropic) points -> polar space type.
E8 mod 2 (det 1, no radical) included as the nondegenerate comparison.
"""
import json, os, itertools
import numpy as np
from sympy.combinatorics import Permutation, PermutationGroup
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def T(p, q, r):
    n = p + q + r - 2; A = [[0] * n for _ in range(n)]
    for i in range(n): A[i][i] = 2
    arms = [p, q, r]; idx = 1; edges = []
    for a in arms:
        prev = 0
        for _ in range(a - 1): edges.append((prev, idx)); prev = idx; idx += 1
    for a, b in edges: A[a][b] = A[b][a] = -1
    return A
def nullspace(A, p):
    n = len(A); M = [[x % p for x in row] for row in A]; piv = []; r = 0
    for c in range(n):
        pr = next((i for i in range(r, n) if M[i][c]), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; iv = pow(M[r][c], -1, p); M[r] = [x * iv % p for x in M[r]]
        for i in range(n):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(a - f * b) % p for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    out = []
    for f in [c for c in range(n) if c not in piv]:
        v = [0] * n; v[f] = 1
        for i, c in enumerate(piv): v[c] = (-M[i][f]) % p
        out.append(v)
    return out
def analyse(name, A, p):
    n = len(A); R = nullspace(A, p)
    refl = []
    for i in range(n):
        M = np.eye(n, dtype=np.int64)
        for j in range(n): M[i, j] = (M[i, j] - A[j][i]) % p
        refl.append(M)
    # quotient by radical: complement coordinates
    Rv = [np.array(r) for r in R]; drop = []
    for r in Rv:
        d = next(i for i in range(n) if r[i] and i not in drop); drop.append(d)
    keep = [i for i in range(n) if i not in drop]
    def red(v):
        v = np.array(v) % p
        for r, d in zip(Rv, drop):
            if v[d]: v = (v - v[d] * pow(int(r[d]), -1, p) * r) % p
        return v
    d = len(keep)
    pts = []
    for v in itertools.product(range(p), repeat=d):
        if any(v) and next(x for x in v if x) == 1: pts.append(v)
    pidx = {v: i for i, v in enumerate(pts)}
    def lift(v): w = np.zeros(n, dtype=np.int64); w[keep] = v; return w
    def normp(w):
        w = red(w)[keep]; f = next(x for x in w if x); return tuple(int(x) for x in (w * pow(int(f), -1, p)) % p)
    perms = [Permutation([pidx[normp(M @ lift(v))] for v in pts]) for M in refl]
    order = int(PermutationGroup(perms).order())
    # quadratic form Q(x) = sum x_i^2 + sum_{i<j} A_ij x_i x_j  (Q(alpha)=1)
    Aint = np.array(A)
    def Qf(w): return int(sum(w[i] * w[i] for i in range(n)) + sum(A[i][j] * w[i] * w[j] for i in range(n) for j in range(i + 1, n))) % p
    q_on_radical = [Qf(r) for r in Rv]
    entry = dict(diagram=name, rank=n, det=int(round(np.linalg.det(Aint))), p=p, radical_dim=len(R), quotient_dim=d, points=len(pts), group_order=order)
    if all(x == 0 for x in q_on_radical):
        sing = sum(1 for v in pts if Qf(lift(v)) == 0); entry["singular_points"] = sing; entry["form"] = "quadratic (descends)"
    else:
        entry["form"] = "Q does not descend (Q(radical) != 0): alternating/symplectic quotient" if p == 2 else "Q(radical) != 0"
        entry["singular_points"] = len(pts) if p == 2 else None
    print(entry, flush=True)
    return entry
cases = [("E6=T233", T(2, 3, 3), 3), ("E7=T234", T(2, 3, 4), 2), ("E8=T235", T(2, 3, 5), 2), ("E8=T235", T(2, 3, 5), 3),
         ("T334", T(3, 3, 4), 3), ("T245", T(2, 4, 5), 2), ("T238", T(2, 3, 8), 2), ("E10=T237", T(2, 3, 7), 2)]
out = [analyse(*c) for c in cases]
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12846c_radical_family.json"), "w"), indent=1)
print("done")
