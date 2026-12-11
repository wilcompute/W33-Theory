r"""Pass 12857d -- arithmetic realisation of the factor-cycling Z3 (the missing ingredient of S3 wr S3 after the 432-surface
of pass 12856c) by Galois twisting.
Group side: in the stabiliser of a trinification t (S3 wr S3), elements of order 3 that cycle the three grids (W(A2)^3 orbits on
the 27 lines), by trace; their centralisers in W(E6).  Any twist of a surface with automorphism s has Galois group inside C(s),
and |C(s)| <= 648 < 1296, so twisting can never give the whole trinification group.
Surface side: F = generic cubic invariant under s: (x,y,z,w) -> (x,z,w,y) (Lefschetz: s has 3 fixed points on F, so trace 0 on
the E6 lattice, class A2^2); K = Q(2cos(2pi/7)) cyclic cubic; B = sum_k tau^k(theta) S^k; F'(x) = F(Bx) is defined over Q.
Checks: split primes give #F' = #F (isomorphic over F_p); inert primes give a'_p = tr(Frob s^{+-1}); compare the inert-prime a'
distribution with the coset traces of grid-cycling elements of C(s) versus the base (non-cycling) traces."""
import json, os, io, contextlib, itertools
import numpy as np
import sympy as sp
from collections import Counter
from math import log
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12856c_norm_form_surfaces.py')).read().split("# ---- grid and its rows/cols")[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
src2 = open(os.path.join(HERE, 'explore_pass12856c_norm_form_surfaces.py')).read()
exec(src2[src2.index("def dpoly"):src2.index("def legendre")])
key = lambda M: M.tobytes()
def morder(M):
    k, X = 1, M.copy()
    while not np.array_equal(X, I6): X = X @ M; k += 1
    return k
t = iso[0]
stabL = [(M, N) for M, N in W if ptkey(M @ np.array(t)) == t]
Sset = {key(M) for M, _ in stabL}
def reflm(r):
    r = np.array(r); return I6 - np.outer(r, (A @ r))
gens = [reflm(r) for r in roots if key(reflm(r)) in Sset]
Nof = {key(M): N for M, N in W}
WA = {key(I6): I6}; fr = [I6]
while fr:
    nx_ = []
    for X in fr:
        for g in gens:
            Y = g @ X
            if key(Y) not in WA: WA[key(Y)] = Y; nx_.append(Y)
    fr = nx_
img = lambda N, i: widx[tuple(N @ np.array(wts[i]))]
grids = []
seen = set()
for i in range(27):
    if i in seen: continue
    o = {img(Nof[k], i) for k in WA}; seen |= o; grids.append(frozenset(o))
assert sorted(len(g) for g in grids) == [9, 9, 9]
def gperm(N):
    return tuple(grids.index(frozenset(img(N, i) for i in g)) for g in grids)
res = {'grids': [len(g) for g in grids]}
cyclers = [(M, N) for M, N in stabL if gperm(N) in ((1, 2, 0), (2, 0, 1)) and morder(M) == 3]
res['order3_grid_cyclers_by_trace'] = dict(Counter(int(round(np.trace(M))) for M, _ in cyclers))
s0 = next((M, N) for M, N in cyclers if int(round(np.trace(M))) == 0)
Cs = [(M, N) for M, N in W if np.array_equal(M @ s0[0], s0[0] @ M)]
res['centraliser_order_trace0_cycler'] = len(Cs)
res['centraliser_orders_by_trace'] = {tr: len([1 for M, _ in W if np.array_equal(M @ c[0], c[0] @ M)])
                                      for tr, c in {int(round(np.trace(M))): (M, N) for M, N in cyclers}.items()}
# C(s) acts on the grids? (s permutes grids; centraliser elements need not preserve the grid triple)
def grid_action(N):
    ims = [frozenset(img(N, i) for i in g) for g in grids]
    return tuple(grids.index(x) for x in ims) if all(x in grids for x in ims) else None
res['centraliser_preserves_triad'] = sum(1 for _, N in Cs if grid_action(N) is not None)
# coset trace distributions: traces of g s and g s^-1 for g in C(s)  (Frobenius at inert primes, base Frob g)
s = s0[0]; s2 = s @ s
dist_base = Counter(int(round(np.trace(M))) for M, _ in Cs)
dist_coset = Counter(int(round(np.trace(M @ s))) for M, _ in Cs) + Counter(int(round(np.trace(M @ s2))) for M, _ in Cs)
nb, nc = sum(dist_base.values()), sum(dist_coset.values())
res['trace_dist_C(s)'] = {k: round(v / nb, 4) for k, v in sorted(dist_base.items())}
res['trace_dist_coset_C(s)s'] = {k: round(v / nc, 4) for k, v in sorted(dist_coset.items())}
# ---- surfaces
x = sp.symbols('x0:4'); th = sp.symbols('th')
fK = th ** 3 + th ** 2 - 2 * th - 1
tau = lambda e: sp.rem(sp.expand(e.subs(th, th ** 2 - 2)), fK, th)
Sm = sp.Matrix([[1, 0, 0, 0], [0, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0]])   # (x,y,z,w) -> (x, w, y, z)  i.e. S x
mons = [m for m in itertools.combinations_with_replacement(range(4), 3)]
def act_mon(m):          # image of monomial under x -> S x (variable index map)
    perm = {0: 0, 1: 3, 2: 1, 3: 2}
    return tuple(sorted(perm[i] for i in m))
orbits = []
done = set()
for m in mons:
    if m in done: continue
    o = {m}; mm = m
    for _ in range(3): mm = act_mon(mm); o.add(mm)
    done |= o; orbits.append(sorted(o))
rng = np.random.default_rng(128574)
F = sum(int(rng.integers(-3, 4)) * sum(sp.Mul(*[x[i] for i in m]) for m in o) for o in orbits)
xv = sp.Matrix(x)
assert sp.expand(F.subs(dict(zip(x, list(Sm * xv))), simultaneous=True) - F) == 0
res['invariant_monomial_orbits'] = len(orbits)
t0 = th; t1 = tau(th); t2 = tau(t1)
Bm = t0 * sp.eye(4) + t1 * Sm + t2 * Sm ** 2
Fp = sp.expand(F.subs(dict(zip(x, list(Bm * xv))), simultaneous=True))
P = sp.Poly(Fp, *x)
coeffs = {}
for mon, co in P.terms():
    r = sp.Poly(sp.rem(sp.expand(co), fK, th), th)
    assert all(c == 0 for c in r.all_coeffs()[:-1]) or r.degree() == 0, (mon, r)
    coeffs[mon] = sp.Rational(r.all_coeffs()[-1]) if r.degree() == 0 else sp.Rational(r.as_expr())
den = sp.ilcm(*[c.q for c in coeffs.values()]); g = sp.igcd(*[int(c * den) for c in coeffs.values()])
polyT = {tuple(m): int(c * den / g) for m, c in coeffs.items() if c != 0}
polyF = {tuple(m): int(c) for m, c in sp.Poly(F, *x).terms()}
res['twist_defined_over_Q'] = True
res['twisted_max_coeff'] = max(abs(v) for v in polyT.values())
PMAX = int(os.environ.get('PMAX', '200'))
primes = [p for p in range(11, PMAX) if all(p % q for q in range(2, int(p ** 0.5) + 1)) and p != 7]
rows = []
for p in primes:
    if not (smooth(polyF, p) and smooth(polyT, p)): rows.append(dict(p=p, bad=True)); continue
    split = p % 7 in (1, 6)
    aF = (count(polyF, p) - 1 - p * p) / p - 1; aT = (count(polyT, p) - 1 - p * p) / p - 1
    rows.append(dict(p=p, split=split, aF=aF, aT=aT))
good = [r for r in rows if not r.get('bad')]
res['bad_primes'] = [r['p'] for r in rows if r.get('bad')]
res['split_primes_equal_counts'] = all(r['aF'] == r['aT'] for r in good if r['split'])
inert = [int(round(r['aT'])) for r in good if not r['split']]
hb, hc = Counter(inert), Counter(inert)
ll = lambda h, d, n: round(sum(c * log(d.get(k, 1e-9) / n) for k, c in h.items()), 1)
res['inert_primes'] = len(inert)
res['inert_a_hist'] = dict(sorted(Counter(inert).items()))
res['inert_loglik'] = {'coset C(s)s (twist)': ll(hc, dist_coset, nc), 'C(s) (no twist)': ll(hb, dist_base, nb)}
res['inert_violations_coset_support'] = sum(c for k, c in Counter(inert).items() if k not in dist_coset)
res['base_a_hist'] = dict(sorted(Counter(int(round(r['aF'])) for r in good).items()))
res['base_violations_C(s)_support'] = sum(1 for r in good if int(round(r['aF'])) not in dist_base)
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12857d_twisted_triad.json'), 'w'), indent=1, default=str)
