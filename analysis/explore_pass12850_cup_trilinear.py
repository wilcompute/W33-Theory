r"""Pass 12850 -- the triple cup product on H^1 of the 11-cell manifold M = H^3/K (K = ker [3,5,3] -> PSL(2,11) x C2).
M is tiled by |G| = 1320 Coxeter orthoschemes: tetrahedron g has vertices of types 0<1<2<3 (vertex of type j = coset of the
parabolic <r_i : i != j>), faces glued g <-> g r_m across mirror m.  With type-ordered vertices this is a Delta-complex, so
Alexander-Whitney gives the cup product; tau(a,b,c) = sum_g eps(g) a(v0v1) b(v1v2) c(v2v3), eps = word-length parity
(the fundamental class).  We compute H^1(M;Q) (must be 10-dim), the alternating trilinear form tau on it, its G-invariance,
and its restriction to the A5 isotypic pieces 3, 3', 4 at a vertex; Yukawa-type matrices Y(h)_ij = tau(e_i, e_j, h).
"""
import json, os, itertools
import numpy as np
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12849f_hyperbolic_H1.py')).read().split('def rank_mod')[0]
exec(src)
for ph in [x for x in range(11) if (x * x - x - 1) % 11 == 0]:
    b = build([3, 5, 3], 11, ph)
    if b is not None: break
gens, npts = b
L, S, gl = closure(gens); N = len(L); e = S[tuple(range(len(L[0]) - 1)) + (1,)]
mult = np.array([[S[compose(L[g], gl[i])] for i in range(4)] for g in range(N)])
lmult = np.array([[S[compose(gl[i], L[g])] for i in range(4)] for g in range(N)])
par = np.array([L[g][-1] for g in range(N)])           # +1 even, -1 odd
def cosets(idx):
    """partition of G into left cosets g<r_i : i in idx> (right multiplication by generators idx)."""
    lab = -np.ones(N, dtype=np.int64); k = 0
    for g in range(N):
        if lab[g] >= 0: continue
        fr = [g]; lab[g] = k
        while fr:
            nx = []
            for x in fr:
                for i in idx:
                    y = mult[x][i]
                    if lab[y] < 0: lab[y] = k; nx.append(y)
            fr = nx
        k += 1
    return lab, k
types = range(4)
# vertex of type j in tetra g: coset of <r_i, i != j>; edge {j<k}: coset of <r_i, i not in {j,k}>; face {j<k<l}: coset of <r_m>
V = {j: cosets([i for i in types if i != j]) for j in types}
Ed = {(j, k): cosets([i for i in types if i not in (j, k)]) for j, k in itertools.combinations(types, 2)}
Fc = {f: cosets([i for i in types if i not in f]) for f in itertools.combinations(types, 3)}
vid = {}; off = 0
for j in types: vid[j] = off; off += V[j][1]
nV = off
eid = {}; off = 0
for t in Ed: eid[t] = off; off += Ed[t][1]
nE = off
fidx = {}; off = 0
for t in Fc: fidx[t] = off; off += Fc[t][1]
nF = off
res = {'vertices': nV, 'edges': nE, 'faces': nF, 'tetrahedra': N, 'euler': nV - nE + nF - N}
# coboundaries (on cochains):  (delta f)(edge v_j v_k) = f(v_k) - f(v_j);  (delta a)(face j<k<l) = a(kl) - a(jl) + a(jk)
import scipy.sparse as sps
r0, c0, x0 = [], [], []
for (j, k), (lab, n) in Ed.items():
    seen = set()
    for g in range(N):
        ed = eid[(j, k)] + lab[g]
        if ed in seen: continue
        seen.add(ed)
        r0 += [ed, ed]; c0 += [vid[k] + V[k][0][g], vid[j] + V[j][0][g]]; x0 += [1, -1]
D0 = sps.csr_matrix((x0, (r0, c0)), shape=(nE, nV))
r1, c1, x1 = [], [], []
for (j, k, l), (lab, n) in Fc.items():
    seen = set()
    for g in range(N):
        fa = fidx[(j, k, l)] + lab[g]
        if fa in seen: continue
        seen.add(fa)
        for (a, bb), s in (((k, l), 1), ((j, l), -1), ((j, k), 1)):
            r1.append(fa); c1.append(eid[(a, bb)] + Ed[(a, bb)][0][g]); x1.append(s)
D1 = sps.csr_matrix((x1, (r1, c1)), shape=(nF, nE))
assert abs(D1 @ D0).sum() == 0
# harmonic 1-cochains = ker D1 cap ker D0^T  (dimension b1)
Lap = (D1.T @ D1 + D0 @ D0.T).astype(float).toarray()
w, U = np.linalg.eigh(Lap)
b1 = int((w < 1e-8).sum()); H = U[:, :b1]
res['b1'] = b1; res['spectral_gap'] = float(w[b1])
# edge index per tetra
E01 = np.array([eid[(0, 1)] + Ed[(0, 1)][0][g] for g in range(N)])
E12 = np.array([eid[(1, 2)] + Ed[(1, 2)][0][g] for g in range(N)])
E23 = np.array([eid[(2, 3)] + Ed[(2, 3)][0][g] for g in range(N)])
def tau(a, b_, c):
    return float(np.sum(par * a[E01] * b_[E12] * c[E23]))
# harmonic forms are cocycles; tau on cohomology is well defined (cocycle representatives)
T = np.zeros((b1, b1, b1))
for i in range(b1):
    for j in range(b1):
        ab = par * H[E01, i] * H[E12, j]
        T[i, j, :] = ab @ H[E23, :]
res['tau_norm'] = float(np.sqrt((T ** 2).sum()))
res['tau_antisymmetry_defect'] = float(np.abs(T + T.transpose(1, 0, 2)).max())
# G action on H^1 (left multiplication relabels cosets); matrix in harmonic basis via projection
def act_edges(h):
    perm = np.zeros(nE, dtype=np.int64)
    for t, (lab, n) in Ed.items():
        for g in range(N):
            perm[eid[t] + lab[g]] = eid[t] + lab[S[compose(L[h], L[g])]]
    return perm
def rep(h):
    perm = act_edges(h)          # cochain pull-back: (h.a)(edge) = a(h^-1 edge); for traces/invariance either convention works
    Hp = np.zeros_like(H); Hp[perm] = H
    # project h.H back onto harmonic space (h maps cocycles to cocycles and coboundaries to coboundaries; harmonic proj = H H^T
    # only up to coboundary, so solve in cohomology: least squares onto [H | im D0])
    B = D0.toarray().astype(float)
    A = np.hstack([H, B])
    coef, *_ = np.linalg.lstsq(A, Hp, rcond=None)
    return coef[:b1]
# G-invariance of tau: tau(Ra,Rb,Rc) = det-sign * tau; check for generators of G (as words: the four generators)
gen_ids = [S[g] for g in gl]
inv_defect = []
Rg = []
for gidx in gen_ids:
    R = rep(gidx); Rg.append(R)
    T2 = np.einsum('ia,jb,kc,abc->ijk', R.T, R.T, R.T, T)
    sgn = L[gidx][-1]
    inv_defect.append(float(min(np.abs(T2 - T).max(), np.abs(T2 + T).max())))
    res.setdefault('generator_sign', []).append(int(np.sign(np.sum(T2 * T))) if res['tau_norm'] > 1e-9 else 0)
res['tau_equivariance_defect'] = max(inv_defect)
# A5 at a vertex: rotations in <r1,r2,r3>; isotypic projectors via characters
sub = closure_from([gl[1], gl[2], gl[3]])[0]
A5 = [S[x] for x in sub if x[-1] == 1]
reps = {x: rep(x) for x in A5}
def order(x):
    k, y = 1, x
    while y != e: y = S[compose(L[y], L[x])]; k += 1
    return k
r5 = (1 + 5 ** 0.5) / 2
tr = {x: np.trace(R) for x, R in reps.items()}
P = {}
# characters of 3, 3', 4 evaluated by class: order 5 elements split by trace on our rep? use explicit character from the 3 itself:
# build projector onto the 4 (rational character) first, then onto 3+3' and split by the order-5 class values
chi4 = {1: 4, 2: 0, 3: 1, 5: -1}
P4 = sum(chi4[order(x)] * reps[x] for x in A5) * 4 / 60
# A5 conjugacy classes (brute force) -> characters of 3, 3', 4
def mul(x, y): return S[compose(L[x], L[y])]
inv = {x: next(y for y in A5 if mul(x, y) == e) for x in A5}
z = next(x for x in A5 if order(x) == 5)
cls5A = {mul(mul(g, z), inv[g]) for g in A5}
def chi(name, x):
    o = order(x)
    if o == 1: return {'3': 3, "3'": 3, '4': 4}[name]
    if o == 2: return {'3': -1, "3'": -1, '4': 0}[name]
    if o == 3: return {'3': 0, "3'": 0, '4': 1}[name]
    a = x in cls5A
    return {'3': r5 if a else 1 - r5, "3'": 1 - r5 if a else r5, '4': -1}[name]
def proj(name):
    d = {'3': 3, "3'": 3, '4': 4}[name]
    return d / 60 * sum(chi(name, x) * reps[x] for x in A5)
def image(Pm):
    u, s_, vh = np.linalg.svd(Pm); k = int((s_ > 1e-6).sum()); return u[:, :k]
B3, B3p, B4 = image(proj('3')), image(proj("3'")), image(proj('4'))
res['A5_block_dims'] = [B3.shape[1], B3p.shape[1], B4.shape[1]]
def restrict(Ba, Bb, Bc): return np.einsum('ia,jb,kc,ijk->abc', Ba, Bb, Bc, T)
blocks = {'3': B3, "3'": B3p, '4': B4}
norms = {}
for (na, Ba), (nb, Bb), (nc, Bc) in itertools.combinations_with_replacement(blocks.items(), 3):
    norms['%s x %s x %s' % (na, nb, nc)] = round(float(np.sqrt((restrict(Ba, Bb, Bc) ** 2).sum())), 6)
res['tau_block_norms'] = norms
# Yukawa-like texture on the 3: Y(h)_ij = tau(e_i, e_j, h) for h in the 3 -> antisymmetric (rank <= 2)
T333 = restrict(B3, B3, B3)
eps = np.zeros((3, 3, 3))
for (i, j, k) in itertools.permutations(range(3)): eps[i, j, k] = np.linalg.det(np.eye(3)[[i, j, k]])
res['tau_333_over_epsilon'] = float(T333[0, 1, 2]); res['tau_333_is_multiple_of_epsilon'] = bool(np.allclose(T333, T333[0, 1, 2] * eps))
# Yukawa with Higgs in the 4 and families in 3 x 3' (a symmetric-in-flavour candidate)
T334 = restrict(B3, B3p, B4)
sv = [np.linalg.svd(np.einsum('abc,c->ab', T334, hh), compute_uv=False) for hh in np.eye(4)]
res['Y_3x3prime_h4_singular_values'] = [[round(float(x), 6) for x in s] for s in sv]
rng = np.random.default_rng(0); hh = rng.normal(size=4)
res['Y_3x3prime_generic_h4_singular_values'] = [round(float(x), 6) for x in np.linalg.svd(np.einsum('abc,c->ab', T334, hh), compute_uv=False)]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850_cup_trilinear.json'), 'w'), indent=1)
# ---- the massless locus det Y(h) = 0 in the Higgs space (the 4 of A5)
R4 = {x: B4.T @ reps[x] @ B4 for x in A5}          # 4x4 orthogonal-ish A5 action on the Higgs block
def detY(h): return float(np.linalg.det(np.einsum('abc,c->ab', T334, h)))
# fit det Y as a cubic form on R^4 (20 monomials)
mons = list(itertools.combinations_with_replacement(range(4), 3))
pts = rng.normal(size=(200, 4))
Amat = np.array([[np.prod(p[list(m)]) for m in mons] for p in pts]); yv = np.array([detY(p) for p in pts])
coef, *_ = np.linalg.lstsq(Amat, yv, rcond=None)
res['detY_cubic_fit_residual'] = float(np.abs(Amat @ coef - yv).max())
def cubic(h): return float(np.array([np.prod(h[list(m)]) for m in mons]) @ coef)
# A5-invariant cubics on the 4: Reynolds average of the 20 monomials, rank of the averaged family
avg = []
for m in mons:
    vals = []
    for p in pts[:60]:
        vals.append(np.mean([np.prod((R4[x].T @ p)[list(m)]) for x in A5]))
    avg.append(vals)
res['dim_A5_invariant_cubics_on_4'] = int(np.linalg.matrix_rank(np.array(avg), tol=1e-9))
res['detY_A5_invariance_defect'] = float(max(abs(cubic(R4[x] @ p) - cubic(p)) for x in A5 for p in pts[:5]) / max(abs(cubic(p)) for p in pts[:5]))
# Clebsch check: realise the 4 as {x in R^5 : sum x = 0}? equivalently: the unique invariant cubic has 27 real lines.
# rank-one Higgs directions: minimise sigma_2 / sigma_1 over the unit sphere
from scipy.optimize import minimize
def ratio(h):
    h = h / np.linalg.norm(h); s_ = np.linalg.svd(np.einsum('abc,c->ab', T334, h), compute_uv=False); return s_[1] / s_[0]
best = []
for t in range(200):
    r = minimize(ratio, rng.normal(size=4), method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
    best.append(r.fun)
res['min_sigma2_over_sigma1'] = float(min(best))
# hierarchy statistics over random Higgs directions
rat = []
for t in range(2000):
    h = rng.normal(size=4); s_ = np.linalg.svd(np.einsum('abc,c->ab', T334, h), compute_uv=False); rat.append((s_[1] / s_[0], s_[2] / s_[0]))
rat = np.array(rat)
res['random_higgs_median_ratios'] = [round(float(np.median(rat[:, 0])), 4), round(float(np.median(rat[:, 1])), 4)]
res['random_higgs_min_s3_over_s1'] = round(float(rat[:, 1].min()), 6)
print({k: res[k] for k in ['detY_cubic_fit_residual', 'dim_A5_invariant_cubics_on_4', 'detY_A5_invariance_defect', 'min_sigma2_over_sigma1', 'random_higgs_median_ratios']})
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850_cup_trilinear.json'), 'w'), indent=1)
