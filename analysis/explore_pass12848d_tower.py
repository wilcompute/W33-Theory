r"""Pass 12848d -- does the radical tower E6 -> T334 -> ... continue?  For every simply-laced T_{p,q,r} of rank <= 12 compute
det and the radical mod 3, then for the key cases the induced nondegenerate form on V/R over F3: dimension, (for even
dimension) the Witt type +/- from the number of singular points, transitivity of the Weyl image on singular points and,
when small enough, its order compared with Omega.  Finding: T336 (rank 10, det -9) has a 2-dim radical, so the odd tower
Q(4,3) [E6] -> Q(6,3) [T334] has no T_{pqr} realisation of Q(8,3); the next odd member is E12 = T239 (det -3) -> Q(10,3).
"""
import json, os, itertools
import numpy as np
from fractions import Fraction
from sympy.combinatorics import Permutation, PermutationGroup
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12846c_radical_family.py')).read().split('def analyse')[0]
exec(src)
P = 3
def det(A):
    import sympy
    return int(sympy.Matrix(A).det())
table = []
for n in range(4, 13):
    for p in range(2, n):
        for q in range(p, n):
            r = n + 2 - p - q
            if r < q: continue
            A = T(p, q, r); dd = det(A)
            if dd % 3 == 0:
                table.append({'T': (p, q, r), 'rank': n, 'det': dd, 'radical_dim_mod3': len(nullspace(A, 3))})
res = {'T_det_divisible_by_3': table}
for t in table: print(t)

def analyse3(pqr, order_limit=2000):
    A = T(*pqr); n = len(A); R = [np.array(r) for r in nullspace(A, 3)]
    Gm = np.array(A) % 3
    # complement basis: drop one pivot coordinate per radical vector after row-reducing radical
    Rm = [list(r) for r in R]; drop = []
    for k, r in enumerate(Rm):   # nullspace() vectors carry a 1 at their own free coordinate and 0 at the others'
        d = next(i for i in range(n) if r[i] % 3 == 1 and all(Rm[j][i] % 3 == 0 for j in range(len(Rm)) if j != k)); drop.append(d)
    keep = [i for i in range(n) if i not in drop]
    def red(v):
        v = np.array(v) % 3
        for r, d in zip(R, drop):
            if v[d]: v = (v - v[d] * pow(int(r[d]), -1, 3) * r) % 3
        return v
    # make radical vectors 'reduced' wrt each other so red() is a projection
    def lift(v): w = np.zeros(n, dtype=np.int64); w[keep] = v; return w
    dim = len(keep)
    refl = []
    for i in range(n):
        M = np.eye(n, dtype=np.int64)
        for j in range(n): M[i, j] = (M[i, j] - A[j][i]) % 3
        refl.append(M)
    sing = []
    for v in itertools.product(range(3), repeat=dim):
        if any(v) and next(x for x in v if x) == 1:
            w = lift(np.array(v))
            if int(w @ Gm @ w) % 3 == 0: sing.append(v)
    sidx = {v: i for i, v in enumerate(sing)}
    def normp(w):
        w = red(w)[keep]; f = next(x for x in w if x); return tuple(int(x) for x in (w * pow(int(f), -1, 3)) % 3)
    perms = []
    for M in refl:
        perms.append([sidx[normp(M @ lift(np.array(v)))] for v in sing])
    # transitivity by union-find
    par = list(range(len(sing)))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for pm in perms:
        for i, j in enumerate(pm): par[f(i)] = f(j)
    norbits = len({f(i) for i in range(len(sing))})
    out = dict(T=pqr, rank=n, quotient_dim=dim, singular_points=len(sing), orbits_on_singular=norbits)
    k = dim // 2
    if dim % 2 == 1:
        out['expected_Q2k3'] = (3 ** (2 * k) - 1) // 2
    else:
        out['O_plus_count'] = (3 ** k - 1) * (3 ** (k - 1) + 1) // 2
        out['O_minus_count'] = (3 ** k + 1) * (3 ** (k - 1) - 1) // 2
        out['type'] = '+' if len(sing) == out['O_plus_count'] else ('-' if len(sing) == out['O_minus_count'] else '?')
    if len(sing) <= order_limit:
        Gp = PermutationGroup([Permutation(pm) for pm in perms]); out['order_on_singular_points'] = str(Gp.order())
    return out
cases = [(2, 3, 3), (3, 3, 4), (3, 3, 5), (3, 3, 6), (2, 4, 4), (2, 3, 6), (2, 3, 9)]
res['quotients'] = []
for c in cases:
    o = analyse3(c, order_limit=1200); res['quotients'].append(o); print(o)
# reference orders
def omega_odd(m, q=3):  # |Omega(2m+1,q)|
    o = q ** (m * m)
    for i in range(1, m + 1): o *= (q ** (2 * i) - 1)
    return o // 2
def omega_even(m, eps, q=3):  # |Omega^eps(2m,q)|
    o = q ** (m * (m - 1)) * (q ** m - eps)
    for i in range(1, m): o *= (q ** (2 * i) - 1)
    return o // 2   # q odd: |SO|=2|Omega|... gcd(4,q^m-eps) factor for PSO not applied
res['Omega_7_3'] = omega_odd(3); res['Omega_5_3'] = omega_odd(2)
res['Omega_plus_8_3'] = omega_even(4, 1); res['Omega_minus_8_3'] = omega_even(4, -1)
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12848d_tower.json'), 'w'), indent=1, default=str)
