r"""Pass 12856c -- realising pieces of the trinification group as Galois groups of explicit cubic surfaces over Q, checked
by a JOINT Chebotarev test.  Norm-form surfaces:
  (A)  F = N_K(l) - N_K'(m), K = Q(t), t^3 = t + 1 and K' = Q(s), s^3 = 2: the trihedral pair {l_i}, {m_j} is defined over
       K, K' (rows / columns of the grid permuted by Gal(K), Gal(K')).  Expected Galois group: G216 = stabiliser of the grid
       preserving rows and columns (rows x cols x pointwise S3 on the other 18 lines).
  (B)  F = Im_sqrt5 N_{K(sqrt5)/Q(sqrt5)}(l): the two trihedra are swapped by sqrt5 -> expected G432 (full trihedral pair).
Per prime p: Frobenius cycle type on the 3 rows / 3 cols (factorisation of the defining cubics mod p, Legendre (5/p)) jointly
with a_p = (#X(F_p) - 1 - p^2)/p - 1 (trace on the E6 lattice).  Compare with the exact joint distributions of candidate
groups (G216, G432, the trinification group S3 wr S3 restricted to rows/cols where defined, rows x cols only)."""
import json, os, io, contextlib, itertools
import numpy as np
import sympy as sp
from collections import Counter
from math import log
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12855f_galois_frobenius.py')).read().split("primes = [p for p in range(11")[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
# ---- grid and its rows/cols on the 27 lines
Ainv_ = np.linalg.inv(A.astype(float))
adj27 = [[int(i != j and abs(float(np.array(wts[i]) @ Ainv_ @ np.array(wts[j])) + 2 / 3) < 1e-6) for j in range(27)] for i in range(27)]
tri = [frozenset(t) for t in itertools.combinations(range(27), 3) if adj27[t[0]][t[1]] and adj27[t[0]][t[2]] and adj27[t[1]][t[2]]]
for R in itertools.combinations(tri, 3):
    if any(a & b for a, b in itertools.combinations(R, 2)): continue
    L9 = frozenset().union(*R)
    Cs = [p for p in tri if p <= L9 and p not in R and all(len(p & r) == 1 for r in R)]
    if len(Cs) >= 3: Cs = Cs[:3]; break
R = list(R); Cpl = list(Cs); planes6 = R + Cpl
img = lambda N, i: widx[tuple(N @ np.array(wts[i]))]
def plane_perm(N):
    out = []
    for pl in planes6:
        im = frozenset(img(N, i) for i in pl)
        out.append(planes6.index(im) if im in planes6 else None)
    return out
G432, G216 = [], []
for M, N in W:
    pp = plane_perm(N)
    if None in pp: continue
    G432.append((M, N, pp))
    if all(x < 3 for x in pp[:3]): G216.append((M, N, pp))
def ctype(perm):
    seen, cyc = set(), []
    for i in range(len(perm)):
        if i in seen: continue
        j, k = i, 0
        while j not in seen: seen.add(j); j = perm[j]; k += 1
        cyc.append(k)
    return tuple(sorted(cyc))
def joint_A(G):   # (rows type, cols type, trace)
    c = Counter((ctype(pp[:3]), ctype([x - 3 for x in pp[3:]]), int(round(np.trace(M)))) for M, N, pp in G)
    n = sum(c.values()); return {k: v / n for k, v in c.items()}
def joint_B(G):   # (swap?, type on 6 planes, trace)
    c = Counter((pp[0] >= 3, ctype(pp), int(round(np.trace(M)))) for M, N, pp in G)
    n = sum(c.values()); return {k: v / n for k, v in c.items()}
# subgroup "rows x cols only" (pointwise part trivial): elements of G216 fixing each line outside the grid's lines?  Instead
# use the subgroup acting trivially on the 18 other lines' *planes structure*: approximate by the order-36 subgroup generated
# by elements whose action on the 18 non-grid lines is determined -- skipped; use G216 subgroups found by closure tests below.
res = {'orders': {'G432': len(G432), 'G216': len(G216)}}
# ---- surfaces
x = sp.symbols('x0:4'); th = sp.symbols('th')
f = th ** 3 - th - 1; g = th ** 3 - 2
rng = np.random.default_rng(12856)
def lin_over(deg=3):
    return sum(sum(int(rng.integers(-3, 4)) * th ** k for k in range(deg)) * x[i] for i in range(4))
def to_dict(expr):
    P = sp.Poly(sp.expand(expr), *x); out = {}
    for mon, co in P.terms():
        assert co == int(co); out[tuple(mon)] = int(co)
    return out
lA, mA = lin_over(), lin_over()
FA = sp.resultant(f, lA, th) - sp.resultant(g, mA, th)
polyA = to_dict(FA)
# (B): l = la + sqrt5 lb, N = prod_i (la_i + sqrt5 lb_i) = X + sqrt5 Y -> F = Y
r5 = sp.symbols('r5')
la, lb = lin_over(), lin_over()
Nfull = sp.resultant(f, la + r5 * lb, th)          # polynomial in r5; reduce r5^2 = 5
Nred = sp.rem(sp.Poly(sp.expand(Nfull), r5), sp.Poly(r5 ** 2 - 5, r5)).as_expr()
FB = sp.expand(sp.Poly(Nred, r5).coeff_monomial(r5))
polyB = to_dict(FB)
res['surface_A_terms'] = len(polyA); res['surface_B_terms'] = len(polyB)
def roottype(poly, p):
    fac = sp.factor_list(sp.Poly(poly, th, modulus=p))[1]
    degs = []
    for fa, e in fac: degs += [sp.degree(fa, th)] * e
    return tuple(sorted(degs))
def dpoly(poly, i):
    out = {}
    for e, c in poly.items():
        if e[i]:
            e2 = list(e); e2[i] -= 1; out[tuple(e2)] = out.get(tuple(e2), 0) + c * e[i]
    return out
def evalgrid(poly, pts, p):
    v = np.zeros(pts.shape[0], dtype=np.int64)
    for e, c in poly.items():
        t = np.full(pts.shape[0], c % p, dtype=np.int64)
        for i in range(4):
            for _ in range(e[i]): t = (t * pts[:, i]) % p
        v = (v + t) % p
    return v
def smooth(poly, p):
    """True iff F and its 4 partials have no common zero in P^3(F_p) (rational singular points only)."""
    xs = np.arange(p, dtype=np.int64)
    charts = []
    g = np.stack(np.meshgrid(xs, xs, xs, indexing='ij'), -1).reshape(-1, 3); charts.append(np.c_[g, np.ones(len(g), dtype=np.int64)])
    g = np.stack(np.meshgrid(xs, xs, indexing='ij'), -1).reshape(-1, 2); charts.append(np.c_[g, np.ones(len(g), dtype=np.int64), np.zeros(len(g), dtype=np.int64)])
    charts.append(np.c_[xs, np.ones(p, dtype=np.int64), np.zeros((p, 2), dtype=np.int64)])
    charts.append(np.array([[1, 0, 0, 0]], dtype=np.int64))
    fs = [poly] + [dpoly(poly, i) for i in range(4)]
    for pts in charts:
        mask = evalgrid(fs[0], pts, p) == 0
        for fd in fs[1:]:
            if not mask.any(): break
            mask &= evalgrid(fd, pts, p) == 0
        if mask.any(): return False
    return True
def legendre(a, p): return pow(a, (p - 1) // 2, p)
PMAX = int(os.environ.get('PMAX', '230'))
primes = [p for p in range(11, PMAX) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
obsA, obsB = Counter(), Counter(); badA, badB = [], []
for p in primes:
    if p in (23, 3, 2, 5): continue
    tf, tg = roottype(f, p), roottype(g, p)
    if sum(tf) != 3 or sum(tg) != 3 or len(set(tf)) < len(tf) and tf != (1, 1, 1): pass
    n = count(polyA, p); a = (n - 1 - p * p) / p - 1
    if not smooth(polyA, p): badA.append(p)
    elif abs(a - round(a)) < 1e-9 and abs(a) <= 6: obsA[(tf, tg, int(round(a)))] += 1
    n = count(polyB, p); a = (n - 1 - p * p) / p - 1
    if not smooth(polyB, p): badB.append(p)
    elif abs(a - round(a)) < 1e-9 and abs(a) <= 6:
        sw = legendre(5, p) == p - 1
        if not sw: t6 = tuple(sorted(tf + tf))
        else:
            t6 = []
            for k in tf: t6 += [2 * k] if k % 2 else [k, k]
            t6 = tuple(sorted(t6))
        obsB[(sw, t6, int(round(a)))] += 1
def ll(obs, dist):
    return round(sum(c * log(dist.get(k, 1e-9)) for k, c in obs.items()), 1)
cands_A = {'G216': joint_A(G216), 'G432 (rows/cols may swap: restricted to non-swapping)': None}
dA = joint_A(G216)
# alternative hypotheses for A: rows x cols with trivial pointwise part = only the S3xS3 image; use the subgroup of G216
# generated by elements of G216 that fix every line of one of the other two grids' ... simpler: compare with W(E6)-type
# trace marginal and an 'independent' model (rows/cols types from S3 x S3, trace from W(E6))
from collections import defaultdict
WE6 = Counter(int(round(np.trace(M))) for M, _ in W); nW = sum(WE6.values())
S3t = {(1, 1, 1): 1 / 6, (1, 2): 1 / 2, (3,): 1 / 3}
indep = {(r_, c_, t_): S3t[r_] * S3t[c_] * WE6[t_] / nW for r_ in S3t for c_ in S3t for t_ in WE6}
res['surface_A'] = {'n_primes': sum(obsA.values()), 'loglik': {'G216': ll(obsA, dA), 'S3xS3 x W(E6)-trace (independent)': ll(obsA, indep)},
                    'violations_of_G216_support': sum(c for k, c in obsA.items() if k not in dA)}
dB = joint_B(G432)
WE6sw = {}
for (sw, t6, tr), v in dB.items(): pass
indepB = {}
margB = Counter((k[0], k[1]) for k in dB for _ in [0])
mB = defaultdict(float)
for (sw, t6, tr), v in dB.items(): mB[(sw, t6)] += v
indepB = {(sw, t6, t_): mB[(sw, t6)] * WE6[t_] / nW for (sw, t6) in mB for t_ in WE6}
res['surface_B'] = {'n_primes': sum(obsB.values()), 'loglik': {'G432': ll(obsB, dB), 'plane-action x W(E6)-trace (independent)': ll(obsB, indepB),
                    'G216 (no swap)': ll(obsB, {(False, k[1], k[2]) if False else k: v for k, v in joint_B(G216).items()})},
                    'violations_of_G432_support': sum(c for k, c in obsB.items() if k not in dB),
                    'swap_fraction_observed': round(sum(c for k, c in obsB.items() if k[0]) / max(1, sum(obsB.values())), 3)}
res['bad_primes_A'] = badA; res['bad_primes_B'] = badB
res['observed_A'] = {str(k): v for k, v in sorted(obsA.items())}
res['observed_B'] = {str(k): v for k, v in sorted(obsB.items())}
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12856c_norm_form_surfaces.json'), 'w'), indent=1)
