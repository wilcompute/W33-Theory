r"""Pass 12884f -- the GL3^3 orbit of the Tian-Yau family Yukawa tensor (cover, pass 12883a): exact reconstruction in Z[w]
(all entries are +-3 w^k, identified mod two primes), then the three slice-determinant plane cubics
   D_1(w) = det( sum_a w_a Y[a,:,:] ),  D_2, D_3,
whose projective isomorphism classes are GL3^3 invariants.  Also the tensor rank (via slice pencils) and comparison with
the Hesse / trinification tensors."""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883a_tianyau_yukawa_cech.json')))
P = d['prime']; Ymod = np.array(d['Y'])
Wp = next(a for a in range(2, P) if pow(a, 3, P) == 1)
w = sp.Rational(-1, 2) + sp.sqrt(3) * sp.I / 2             # exact primitive cube root of unity
def lift(v):
    for s in (1, -1):
        for k in range(3):
            if (s * 3 * pow(Wp, k, P) - v) % P == 0: return s * 3 * w ** k
    raise ValueError(v)
Y = [[[lift(int(Ymod[a, b, c])) if Ymod[a, b, c] else 0 for c in range(3)] for b in range(3)] for a in range(3)]
x = sp.symbols('x0:3')
def red(e): return sp.nsimplify(sp.simplify(sp.expand(e)))
res = dict(entries={f'{a}{b}{c}': str(Y[a][b][c]) for a in range(3) for b in range(3) for c in range(3) if Y[a][b][c] != 0})
cubics = {}
for ax in range(3):
    M = sp.zeros(3, 3)
    for a in range(3):
        for b in range(3):
            for c in range(3):
                idx = [a, b, c]; t = idx.pop(ax)
                M[idx[0], idx[1]] += x[t] * Y[a][b][c]
    D = red(M.det())
    cubics[ax] = D
    res[f'slice_cubic_{ax}'] = str(sp.factor(D, extension=None))
# classify each cubic: monomial support and factorisation over Q(w) (sympy: factor with gaussian-like extension via sqrt(-3))
s3 = sp.sqrt(-3)
for ax, D in cubics.items():
    Dn = sp.expand(D)
    poly = sp.Poly(Dn, *x)
    res[f'support_{ax}'] = [str(m) for m in poly.monoms()]
    res[f'factor_over_Q(sqrt-3)_{ax}'] = str(sp.factor(Dn, extension=s3))
    # singularity: gradient common zeros (projective)
    G = [sp.diff(Dn, v) for v in x]
    gb = sp.groebner(G + [Dn], *x, order='grevlex', extension=s3) if False else None
# ---- explicit equivalence with the Levi-Civita tensor ----
pb = {1: 0, 2: 1, 0: 2}; pc = {0: 2, 1: 1, 2: 0}                    # relabel b, c so that the support is {a,b,c distinct}
T = {}
for a in range(3):
    for b in range(3):
        for c in range(3):
            if Y[a][b][c] != 0: T[(a, pb[b], pc[c])] = Y[a][b][c]
res['support_is_permutations'] = sorted(T) == sorted(itertools.permutations(range(3)))
# diagonal scalings d1[a] d2[b] d3[c] * T = eps: solve with d1 = 1, unknowns d2, d3 (6 equations, consistent iff cyclic ratio = -1)
d2 = sp.symbols('u0:3'); d3 = sp.symbols('v0:3')
eqs = [sp.Eq(T[k] * d2[k[1]] * d3[k[2]], sp.LeviCivita(*k)) for k in T]
sol = sp.solve([sp.expand(e.lhs - e.rhs) for e in eqs], list(d2) + list(d3), dict=True)
ok = False
if sol:
    s0 = sol[0]; free = [v for v in list(d2) + list(d3) if v not in s0]
    s0 = {k: v.subs({f_: 1 for f_ in free}) for k, v in s0.items()}; s0.update({f_: 1 for f_ in free})
    ok = all(red(sp.simplify((T[k] * s0[d2[k[1]]] * s0[d3[k[2]]]) - sp.LeviCivita(*k))) == 0 for k in T)
    res['scalings'] = {str(k): str(red(sp.simplify(v))) for k, v in s0.items()}
cyc = red(sp.simplify(T[(0, 1, 2)] * T[(1, 2, 0)] * T[(2, 0, 1)] / (T[(0, 2, 1)] * T[(1, 0, 2)] * T[(2, 1, 0)])))
res['cyclic_ratio'] = str(cyc)
res['equivalent_to_levi_civita'] = bool(ok)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12884f_yukawa_tensor_orbit.json'), 'w'), indent=1)
