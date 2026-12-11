r"""Pass 12881a.
(B) E8 = A2 + E6 + (27,3)+(27bar,3bar) state by state: in the Eisenstein gauge the six lifts of p form an A2 hexagon; the lifts of
    the 12 states orthogonal to p give 72 vectors -- are they the E6 root system orthogonal to that A2 (reflection-closed, rank 6)?
    The lifts of the 27 partners give 162 = 2 x 27 x 3; their projections onto the E6 span: are they the 54 minimal vectors of E6*
    (norm 4/3, the 27 + 27bar), each three times?  And does the Bargmann meet/skew relation of partners (pass 12876a) equal the
    E6 weight relation (meet <=> inner product of the 27-weights = 1/3 ... computed directly)?
(A) Image of the stabiliser of p (648) in PU(p^perp): order; equal to the Hessian group 216 (projective qutrit Clifford)?
(C) Phase space: in p^perp the 4 MUBs are 4 striations of AG(2,3) with the 9 SIC states as points (orthogonality = incidence):
    each basis = 3 disjoint lines covering the 9 points.
(5) Hesse pencil member selected: cubic semi-invariants of the stabiliser image on p^perp (in the qutrit stabiliser frame).
(1) Tian-Yau Z3 x -> diag(1,1,w,w^2) x on the 9 flexes of the Fermat curve in the invariant planes x3 = 0 and x0 = 0: orbits."""
import json, os, io, contextlib, itertools
import numpy as np
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
# reuse pass 12879a machinery (permutations of the 40 rays and the lift function)
src = open(os.path.join(HERE, 'explore_pass12879a_symmetry_colouring_design.py')).read().split('# (4) orthogonal movers')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
src2 = open(os.path.join(HERE, 'explore_pass12879a_symmetry_colouring_design.py')).read()
exec(src2[src2.index('def lift(q):'):src2.index('tr = []')])
res = {}
V = VW; G0 = GW; O = OW
w = np.exp(2j * np.pi / 3)
# Eisenstein gauge
phase = {0: 0.0}; q_ = [0]
nz = ~O & ~np.eye(40, dtype=bool)
while q_:
    a = q_.pop(0)
    for b in range(40):
        if b in phase or not nz[a, b]: continue
        phase[b] = (np.pi / 2 - np.angle(G0[a, b])) + phase[a]; q_.append(b)
VE = [np.exp(1j * phase[k]) * V[k] for k in range(40)]
z6 = [np.exp(1j * np.pi * k / 3) for k in range(6)]
R8 = lambda x: np.concatenate([x.real, x.imag]) * np.sqrt(2)
lift6 = lambda a: [R8(z * VE[a]) for z in z6]
p = 0
A2 = np.array(lift6(p))
orth_states = [a for a in range(40) if O[p, a]]
part = [a for a in range(40) if a != p and not O[p, a]]
E6r = np.array([v for a in orth_states for v in lift6(a)])
res['E6_count'] = len(E6r)
res['E6_orthogonal_to_A2'] = bool(np.allclose(E6r @ A2.T, 0))
res['E6_rank'] = int(np.linalg.matrix_rank(E6r, tol=1e-8))
Rset = {tuple(np.round(r, 6)) for r in E6r}
res['E6_reflection_closed'] = all(tuple(np.round(b - (a @ b) * a, 6)) in Rset for a in E6r for b in E6r)
res['A2_is_hexagon'] = sorted({round(float(x), 6) for x in (A2 @ A2.T).flatten()}) == [-2.0, -1.0, 1.0, 2.0]
P162 = np.array([v for a in part for v in lift6(a)])
res['partner_lifts'] = len(P162)
# projection onto E6 span
Q = np.linalg.svd(E6r.T)[0][:, :6]
proj = P162 @ Q
norms = sorted({round(float(x), 6) for x in np.sum(proj ** 2, axis=1)})
res['partner_projection_norms'] = norms
uniq = {}
for v, a in zip(proj, [a for a in part for _ in range(6)]):
    k = tuple(np.round(v, 5)); uniq.setdefault(k, set()).add(a)
res['distinct_projections'] = len(uniq)
res['projections_multiplicity'] = sorted({len(s) for s in uniq.values()})
# 27 weights: projections whose A2-component lies in one fixed weight class; pick the partner's lift with fixed A2 pairing class
# For each partner take the lift whose pairings with the A2 hexagon are (1, 1, 0, -1, -1, 0) up to rotation -> choose the lift with
# maximal pairing with A2[0]; its E6 projection is a weight of the 27 (or 27bar).
QA = np.linalg.svd(A2.T)[0][:, :2]
lam0 = None; w27 = {}
for a in part:
    L = lift6(a)
    if lam0 is None: lam0 = (L[0] @ QA) @ QA.T
    cand = [v for v in L if np.allclose((v @ QA) @ QA.T, lam0, atol=1e-6)]
    if cand: w27[a] = cand[0] @ Q
res['partners_with_fixed_A2_weight'] = len(w27)
part = [a for a in part if a in w27]
W27 = np.array([w27[a] for a in part])
gram = np.round(W27 @ W27.T, 5)
res['weight_gram_values'] = sorted(set(gram.flatten().tolist()))
# compare with Bargmann meet/skew of partners: meet <=> orthogonal or |arg Delta(p,a,b)| = 90
def meets(a, b):
    if O[a, b]: return True
    D = G0[p, a] * G0[a, b] * G0[b, p]
    return abs(abs(np.degrees(np.angle(D))) - 90) < 1
tab = Counter()
for i, a in enumerate(part):
    for j, b in enumerate(part):
        if i < j: tab[(float(gram[i, j]), 'meet' if meets(a, b) else 'skew')] += 1
res['weight_inner_product_vs_meet'] = {f'{k[0]},{k[1]}': v for k, v in sorted(tab.items())}
res['meet_skew_is_E6_weight_relation'] = all(len({m for (ip, m) in tab if ip == x}) == 1 for x in {ip for ip, _ in tab})
# (A) stabiliser image on p^perp
stab = [q for q, m in allperms.items() if m == 'unitary' and q[p] == p]
Pp = np.eye(4) - np.outer(V[p], V[p].conj())
Bp = np.linalg.svd(Pp)[0][:, :3]                                    # orthonormal basis of p^perp
mats = []
for q in stab:
    U, ok = lift(q)
    if not ok: continue
    M = Bp.conj().T @ U @ Bp
    M = M / np.linalg.det(M) ** (1 / 3)
    mats.append(M)
def pkey(M):
    k = np.argmax(np.abs(M.flatten()) > 1e-6); ph_ = M.flatten()[k] / abs(M.flatten()[k])
    return tuple(np.round((M / ph_).flatten(), 5))
res['stabiliser_image_PU3_order'] = len({pkey(M) for M in mats})
res['image_is_hessian_216'] = res['stabiliser_image_PU3_order'] == 216
# (C) AG(2,3) striations
def sic_rays(p):
    out = []
    for a in [x for x in range(40) if x != p and not O[p, x]]:
        x = Pp @ V[a]; x /= np.linalg.norm(x)
        if not any(abs(abs(np.vdot(x, y)) - 1) < 1e-9 for y in out): out.append(x)
    return out
S9 = sic_rays(p)
lines_p = [sorted(set(b) - {p}) for b in [sorted(bb) for bb in bases] if p in b]
striation_ok = True
for Bl in lines_p:
    cover = []
    for m in Bl:
        cover.append(frozenset(i for i, s in enumerate(S9) if abs(np.vdot(s, V[m])) < 1e-9))
    striation_ok &= all(len(c) == 3 for c in cover) and len(set().union(*cover)) == 9
res['MUBs_are_AG23_striations'] = bool(striation_ok)
# (5) invariant dimensions of the Hessian image (648 lifted SU(3) elements): Molien-type averages of tr Sym^k
def sym_trace(M, k):
    ev = np.linalg.eigvals(M)
    return sum(np.prod([ev[i] for i in m]) for m in itertools.combinations_with_replacement(range(3), k))
res['hessian_invariant_dims'] = {k: round(float(np.real(np.mean([sym_trace(M, k) for M in mats]))), 4) for k in (3, 6, 9, 12)}
# (5-old) cubic semi-invariants of the stabiliser image (in the p^perp basis Bp)
monos = [m for m in itertools.combinations_with_replacement(range(3), 3)]
def cubic_action(M):
    # coefficients of f(M^-1 x) for each monomial basis element, via evaluation at random points + solve
    pts_ = np.random.default_rng(1).normal(size=(20, 3)) + 1j * np.random.default_rng(2).normal(size=(20, 3))
    E = np.array([[np.prod([x[i] for i in m]) for m in monos] for x in pts_])
    Minv = np.linalg.inv(M)
    Et = np.array([[np.prod([(Minv @ x)[i] for i in m]) for m in monos] for x in pts_])
    return np.linalg.lstsq(E, Et, rcond=None)[0]
# semi-invariant: f o g^-1 = chi(g) f.  Collect common eigenvectors of a few generators
sub = mats[:: max(1, len(mats) // 12)][:12]
acts = [cubic_action(M) for M in sub]
# solve for f with (A_g - chi_g I) f = 0 for all g with unknown chi in cube roots of unity: try all chi patterns via eigen-decomp of A_0
vals, vecs = np.linalg.eig(acts[1])
semi = []
for k in range(len(vals)):
    f = vecs[:, k]
    if all(np.linalg.matrix_rank(np.column_stack([A_ @ f, f]), tol=1e-6) == 1 for A_ in acts): semi.append(f)
res['cubic_semi_invariants_found'] = len(semi)
# express in the qutrit stabiliser frame: test whether a semi-invariant is proportional to x^3+y^3+z^3 + lam xyz after the
# frame change -- report its Hesse-pencil coordinate by evaluating on the SIC rays (flexes: all pencil members vanish there)
if semi:
    f = semi[0]
    vals_on_sic = [abs(sum(c * np.prod([(Bp.conj().T @ s)[i] for i in m]) for c, m in zip(f, monos))) for s in S9]
    res['semi_invariant_vanishes_on_SIC'] = bool(max(vals_on_sic) < 1e-6)
# (1) Tian-Yau Z3 on the Fermat flexes in invariant planes
g = np.diag([1, 1, w, w * w])
flexes = []
for plane in (3, 0):
    other = [i for i in range(4) if i != plane]
    pts3 = []
    for zero in range(3):
        rest = [c for c in range(3) if c != zero]
        for a in range(3):
            x = np.zeros(4, complex); x[other[rest[0]]] = 1; x[other[rest[1]]] = -w ** a
            pts3.append(x)
    def keyp(x):
        k = np.argmax(np.abs(x) > 1e-9); return tuple(np.round(x / x[k], 6))
    ks = [keyp(x) for x in pts3]
    orbit_sizes = []
    seen = set()
    for x in pts3:
        k = keyp(x)
        if k in seen: continue
        orb = {k}; y = x
        for _ in range(2): y = g @ y; orb.add(keyp(y))
        seen |= orb; orbit_sizes.append(len(orb))
    res[f'TY_Z3_orbits_on_flexes_plane_x{plane}=0'] = sorted(orbit_sizes)
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12881a_e8_hessian_phase_space.json'), 'w'), indent=1, default=str)
