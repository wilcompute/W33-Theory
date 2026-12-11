r"""Pass 12871a.
(1) Mod-3 analogue of the parallel equivariance search.  Module U = F_3^3 = (A2*/A2)^3 with the glue (repetition) code
    C = <(1,1,1)>, C^perp = sum-zero plane (contains C: char 3 divides |S3|).  Groups: the split triality S3 (coordinate
    permutations) and the full code-preserving monomial group S3 x {+-1} (order 12).  Count equivariant linear maps
    U -> wedge^2 U, C^perp/C -> wedge^2 U, C^perp -> wedge^2(C^perp) by brute force.  With -1 in the group every linear
    equivariant map into wedge^2 vanishes (f(-v) = f(v) = -f(v)); mod 2 this parity argument is absent.
(2) The parallel 8 frames have stabiliser C6.  In our embedded copy of the order-48 group (pass 12869a): number of cyclic
    subgroups of order 6, their normalisers, fixed vectors in D4/2D4 = F_2^4 and fixed objects of their preimages in W(F4).
(3) Up sector with a rank-one direction that is NOT triality invariant: u = e_1 (or random) with S3-doublet corrections at
    eps = 0.2; percentile of c_u = 0.569."""
import json, os, io, contextlib, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
# (1)
U = [np.array(v) for v in itertools.product(range(3), repeat=3)]
pairs = [(0, 1), (0, 2), (1, 2)]
def wedge_action(M):            # action of M (3x3) on wedge^2 F3^3 in basis e01, e02, e12
    W2 = np.zeros((3, 3), int)
    for c, (i, j) in enumerate(pairs):
        for r, (k, l) in enumerate(pairs):
            W2[r, c] = (M[k, i] * M[l, j] - M[l, i] * M[k, j]) % 3
    return W2
perms = [np.eye(3, dtype=int)[list(p)] for p in itertools.permutations(range(3))]
S3 = perms; S3pm = perms + [(2 * P) % 3 for P in perms]
def count_equiv(group, dom_basis, tgt_dim, tgt_act, dom_act):
    """count linear maps f: span(dom_basis) -> F3^tgt_dim with tgt_act(g) f = f dom_act(g)"""
    n = len(dom_basis); cnt = 0
    for entries in itertools.product(range(3), repeat=n * tgt_dim):
        F = np.array(entries).reshape(tgt_dim, n)
        if all(np.array_equal((tgt_act(g) @ F) % 3, (F @ dom_act(g)) % 3) for g in group): cnt += 1
    return cnt
ident = lambda g: g
res['Hom_S3(U, wedge2 U)'] = count_equiv(S3, [0, 1, 2], 3, wedge_action, ident)
res['Hom_S3xpm(U, wedge2 U)'] = count_equiv(S3pm, [0, 1, 2], 3, wedge_action, ident)
# C^perp (sum-zero plane) basis b1 = (1,2,0), b2 = (0,1,2); action matrices in this basis
Bp = np.array([[1, 0], [2, 1], [0, 2]])
def restrict(g):
    img_ = (g @ Bp) % 3
    sol = []
    for col in img_.T:
        for a, b in itertools.product(range(3), repeat=2):
            if np.array_equal((a * Bp[:, 0] + b * Bp[:, 1]) % 3, col): sol.append([a, b]); break
    return np.array(sol).T
res['Hom_S3(Cperp, wedge2 U)'] = count_equiv(S3, [0, 1], 3, wedge_action, restrict)
res['Hom_S3xpm(Cperp, wedge2 U)'] = count_equiv(S3pm, [0, 1], 3, wedge_action, restrict)
# C^perp/C is 1-dim: action = scalar on the quotient
def quot(g):
    r = restrict(g)            # basis b1, b2 with C = span(b1 + b2)?  find C in this basis
    return r
Cvec = np.array([1, 1, 1])
cc = next((a, b) for a, b in itertools.product(range(3), repeat=2) if np.array_equal((a * Bp[:, 0] + b * Bp[:, 1]) % 3, Cvec))
res['C_in_Cperp_coords'] = list(cc)
def quot_scalar(g):
    r = restrict(g)
    # pick complement vector b1 (if not in C); its image mod C gives a scalar
    v = np.array([1, 0]); w = (r @ v) % 3
    for s in (1, 2):
        for t in range(3):
            if np.array_equal((w - s * v - t * np.array(cc)) % 3, np.zeros(2, int)): return np.array([[s]])
    return None
res['Hom_S3(Cperp/C, wedge2 U)'] = count_equiv(S3, [0], 3, wedge_action, quot_scalar)
res['Hom_S3xpm(Cperp/C, wedge2 U)'] = count_equiv(S3pm, [0], 3, wedge_action, quot_scalar)
# mod-2 comparison for the same permutation module (F2^3, S3): Hom_S3(F2^3, wedge2 F2^3)
def count_equiv2(group, n, tdim, tact, dact):
    cnt = 0
    for entries in itertools.product(range(2), repeat=n * tdim):
        F = np.array(entries).reshape(tdim, n)
        if all(np.array_equal((tact(g) @ F) % 2, (F @ dact(g)) % 2) for g in group): cnt += 1
    return cnt
wedge2_mod2 = lambda M: wedge_action(M) % 2
res['Hom_S3(F2^3, wedge2 F2^3)'] = count_equiv2(S3, 3, 3, wedge2_mod2, ident)
# (2) C6 subgroups in our embedded 48 copy
_saved = dict(res)
with contextlib.redirect_stdout(io.StringIO()):
    exec(open(os.path.join(HERE, 'explore_pass12869a_up_clebsch_iso48.py')).read().split("print(json.dumps(res, indent=1))")[0])
res = _saved
Hm = list(H.values())
def ord2(X):
    k, Y = 1, X.copy()
    while not np.array_equal(Y, np.eye(4, dtype=int)): Y = (Y @ X) % 2; k += 1
    return k
o6 = [X for X in Hm if ord2(X) == 6]
C6s = {frozenset(key(np.linalg.matrix_power(X, k) % 2) for k in range(6)) for X in o6}
res['order6_elements'] = len(o6); res['C6_subgroups'] = len(C6s)
F24 = [np.array(v) for v in itertools.product(range(2), repeat=4)]
c6info = []
for Cs in C6s:
    gen6 = next(np.array(k_).reshape(4, 4) for k_ in Cs if ord2(np.array(k_).reshape(4, 4)) == 6)
    fixed = [tuple(v) for v in F24 if np.array_equal((gen6 @ v) % 2, v)]
    norm = sum(1 for X in Hm if all(key((X @ np.array(k_).reshape(4, 4) @ np.linalg.inv(X).round().astype(int)) % 2) in Cs for k_ in Cs))
    c6info.append(dict(fixed_vectors=len(fixed), fixed=fixed))
res['C6_fixed_vectors_in_D4mod2'] = [c['fixed_vectors'] for c in c6info]
res['C6_fixed_sets'] = [c['fixed'] for c in c6info][:2]
# fixed geometric objects of the preimage of one C6
stabMN = [(M, N) for M, N in W if frozenset(img(N, i) for i in pl) == frozenset(pl)]
def m2(M): return key(np.rint(np.linalg.lstsq(Bm, (M @ Bm).astype(float), rcond=None)[0]).astype(int) % 2)
Cs0 = next(iter(C6s))
pre6 = [(M, N) for M, N in stabMN if m2(M) in Cs0]
res['C6_preimage_order'] = len(pre6)
res['C6_preimage_fixed_lines'] = [i for i in range(27) if all(img(N, i) == i for _, N in pre6)]
res['C6_preimage_fixed_roots'] = sum(1 for r in roots if all(tuple(M @ np.array(r)) == tuple(r) for M, _ in pre6))
res['C6_preimage_fixed_trinifications'] = sum(1 for q in iso if all(ptkey(M @ np.array(q)) == q for M, _ in pre6))
res['C6_preimage_lines_orbits'] = sorted(len({img(N, i) for _, N in pre6}) for i in range(27) if i == min({img(N, i) for _, N in pre6}))
# (3) up sector with non-invariant rank-one direction
rng = np.random.default_rng(128711)
cg = lambda *s: rng.normal(size=s) + 1j * rng.normal(size=s)
def cval(Y):
    s = np.linalg.svd(Y, compute_uv=False); return s[2] * s[0] / s[1] ** 2
D1, D2 = np.diag([1, -1, 0]) / np.sqrt(2), np.diag([1, 1, -2]) / np.sqrt(6)
O = lambda a, b, c: np.array([[0, c, b], [c, 0, a], [b, a, 0]], float)
O1, O2 = O(1, -1, 0) / 2, O(1, 1, -2) / np.sqrt(12)
up = {}
for name, uvec in (('u=(1,1,1)/sqrt3', np.ones(3) / np.sqrt(3)), ('u=e1', np.array([1., 0, 0])), ('u=(1,-1,0)/sqrt2', np.array([1., -1, 0]) / np.sqrt(2))):
    cs = []
    for _ in range(8000):
        a = cg(4) / np.sqrt(2); A_ = a[0] * D1 + a[1] * D2 + a[2] * O1 + a[3] * O2
        cs.append(cval(np.outer(uvec, uvec) + 0.2 * A_ + 0.04 * cg(3, 3) / np.sqrt(2)))
    lc = np.log10(cs)
    up[name] = dict(median=round(float(10 ** np.median(lc)), 3), pct_cu=round(float(np.mean(lc < np.log10(0.569))), 3),
                    pct_cd=round(float(np.mean(lc < np.log10(2.771))), 3))
res['rank_one_direction_vs_c'] = up
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12871a_mod3_equivariance_c6_up.json'), 'w'), indent=1, default=str)
