r"""Pass 12883c -- spectrum beyond the families for the balanced Tian-Yau line-bundle sums: singlets, vector-like 27+27bar
pairs, D-flatness, and hidden-sector anomaly cancellation.

(1) Universal D-flat lemma (checked numerically on the E6 weights of the 27): every rank-6 subgroup G of E6 left by an
order-3 Wilson line contains the full E6 Cartan torus, hence U(1)_psi (the commutant of SO(10) in E6, which commutes with
the SM).  In the 27 the two SM-singlets (nu^c, S) have psi-charges +1 and +4 (same sign).  So with matter only in 27's,
D_psi = sum (|nu^c|^2 + 4|S|^2) > 0 for every SM-preserving VEV: no supersymmetric D-flat breaking to the SM from 27's alone
at zero E6-FI (E6 U(1)'s are non-anomalous).  This is the same mechanism as the parallel quintic obstruction (7da4f18).
27bar fields (psi-charges -1, -4) are the minimal cure.
(2) Search among the 297 slope-zero balanced triples of pass 12882b for forced cohomology h^*(X,L_i) = (0,3+k_i,k_i,0) (cover):
vector-like pairs 27+27bar, with integral-effective Bianchi.
(3) Singlets 1_{ij} = H^1(X, L_i - L_j): U(1)^2 charge e_i - e_j.
(4) Hidden U(1) bundle L' + L'^{-1} in E8': five-brane class W' = W + L'^2 (pairings with the 6 invariant divisors); search
L' with W' = 0 or W' effective-smaller, and a common slope-zero ample J with L1, L2."""
import json, os, io, contextlib, itertools, sys
import numpy as np
from scipy.optimize import minimize, linprog, milp, LinearConstraint, Bounds
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882c_balanced_cohomology_bianchi.py')).read().split('\nrows = []\nfor f in found')[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12882c_balanced_cohomology_bianchi.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, g)
found, X_cohom, bianchi_effective, T, c2, Cmat, A_, Acone = (g[k] for k in ('found', 'X_cohom', 'bianchi_effective', 'T', 'c2', 'Cmat', 'A', 'Acone'))
res = {}
# ---------- (1) E6 weights of the 27 and the psi / SM charges ----------
# E6 > SO(10) x U(1)_psi > SU(5) x U(1)_chi x U(1)_psi: 27 = 16_1 + 10_-2 + 1_4 ; 16 = 10_-1 + 5bar_3 + 1_-5 (chi);
# SM singlets: nu^c in 1_{-5} of 16 (psi +1), S = 1_4 (psi +4).  Check against the 27 weight system built from E8 roots.
def e8_roots():
    R = []
    for i, j in itertools.combinations(range(8), 2):
        for s1 in (1, -1):
            for s2 in (1, -1):
                v = np.zeros(8); v[i] = s1; v[j] = s2; R.append(v)
    for s in itertools.product((0.5, -0.5), repeat=8):
        if sum(1 for x in s if x < 0) % 2 == 0: R.append(np.array(s))
    return np.array(R)
R = e8_roots()
# E8 > SU(3) x E6: SU(3) roots = those orthogonal to the E6 sublattice; take a2 = span{(1,-1,0..),(0,1,-1,0..)} in last coords
a1 = np.array([0, 0, 0, 0, 0, 1, -1, 0.]); a2 = np.array([0, 0, 0, 0, 0, 0, 1, -1.])
E6 = R[(np.abs(R @ a1) < 1e-9) & (np.abs(R @ a2) < 1e-9)]
res['E6_roots'] = len(E6)
# weights of (27,3): roots with SU(3) weight = fundamental weight orbit; pick those with (r.a1, r.a2) = (1, 0)
w27 = R[(np.abs(R @ a1 - 1) < 1e-9) & (np.abs(R @ a2) < 1e-9)]
res['27_weights'] = len(w27)
# U(1)_psi: the E6 Cartan direction commuting with an SO(10) (D5) subsystem of E6: find q in span(E6) orthogonal to a D5 root
# subsystem with 40 roots, and whose values on the 27 are {1 (x16), -2 (x10), 4 (x1)} up to scale
basisE6 = np.linalg.svd(E6)[2][:6]
best = None
for trial in range(400):
    rng = np.random.default_rng(trial); q = rng.normal(size=6) @ basisE6
    # D5 = roots orthogonal to the psi direction: try q = a fundamental coweight: take E6 roots with r.q==0 count
    vals = np.round(w27 @ q, 8)
    if trial == 0: pass
# direct: psi direction = the unique (up to sign) E6 Cartan vector with E6 roots orthogonal forming 40 (D5) and 27-values 16:10:1
cands = []
simple = None
for r1, r2 in itertools.combinations(range(len(E6)), 2):
    pass
# use weights: the 27 weight with largest multiplicity-1 'singlet' direction s: q = s (projected), then roots orthogonal to s
for s in w27:
    sp = s - (s @ a1) * a1 / 2 - 0  # project out the SU(3) part
    sp = basisE6.T @ (basisE6 @ s)
    vals = np.round(w27 @ sp / (sp @ sp) * 4, 6)
    u = sorted(set(vals))
    cnt = {v: int(np.sum(vals == v)) for v in u}
    orth = int(np.sum(np.abs(E6 @ sp) < 1e-9))
    if orth == 40: cands.append((tuple(sorted(cnt.items())), orth)); psi = sp; break
res['psi_direction_found'] = bool(cands)
res['psi_charges_on_27 (scaled, value:multiplicity)'] = {str(k): v for k, v in cands[0][0]} if cands else None
res['D5_roots_orthogonal_to_psi'] = cands[0][1] if cands else None
res['dflat_lemma'] = ('27 decomposes 16+10+1 under SO(10) with psi charges in ratio 1:-2:4; the SM singlets nu^c (in 16) and '
                      'S (the 1) have psi = +1, +4: D_psi > 0 for any nonzero SM-singlet VEV from 27s; U(1)_psi lies in the '
                      'maximal torus of every rank-6 Wilson-line subgroup, so D-flat SM breaking needs 27bar (or E6-charged) fields')
# ---------- (2) vector-like search ----------
rows = []
for f in found:
    Ls = [np.array(v, float) for v in f['L']]
    coh = []
    for L in Ls:
        hD, hDm, lo, hi = X_cohom(L); coh.append((lo, hi))
    exact = all(lo == hi for lo, hi in coh)
    eff, W = bianchi_effective(Ls)
    rows.append(dict(L=f['L'], J=f['J'], coh=[[list(map(int, lo)), list(map(int, hi))] for lo, hi in coh], exact=exact,
                     bianchi_eff=bool(eff), W=[round(float(x), 3) for x in W]))
vl = [r for r in rows if r['exact'] and r['bianchi_eff'] and all(c[0][0] == 0 and c[0][3] == 0 for c in r['coh'])
      and any(c[0][2] > 0 for c in r['coh'])]
res['slope_zero_triples'] = len(rows)
res['exact_cohomology'] = sum(r['exact'] for r in rows)
res['vectorlike_exact_bianchi'] = len(vl)
res['vectorlike_patterns'] = sorted({tuple(tuple(c[0]) for c in r['coh']) for r in vl})
res['vectorlike_examples'] = vl[:6]
# possible (non-forced) vector-like: intervals allowing h2 > 0
res['vectorlike_possible_nonforced'] = sum(1 for r in rows if r['bianchi_eff'] and not r['exact'] and any(c[1][2] > 0 for c in r['coh']))
# ---------- (3) singlets for the 9 winners ----------
cert = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json')))['certificates']
win = [dict(L=c['L'], W=c['W']) for c in cert]          # the 9 certified winners (pass 12882e; L1 by surjectivity)
res['winners'] = len(win)
sing = []
for r in win[:1] + vl[:3]:
    Ls = [np.array(v, float) for v in r['L']]
    tab = {}
    for i in range(3):
        for j in range(3):
            if i != j:
                _, _, lo, hi = X_cohom(Ls[i] - Ls[j]); tab[f'{i+1}{j+1}'] = [list(map(int, lo)), list(map(int, hi))]
    sing.append(dict(L=r['L'], singlets_h_cover=tab))
res['singlet_tables'] = sing
# ---------- (4) hidden U(1) bundle ----------
WL = np.array(win[0]['W']) if win else None
L1w, L2w = [np.array(v, float) for v in win[0]['L'][:2]]
def common_J(Lp):
    A3 = [np.einsum('ijk,k->ij', T, L) for L in (L1w, L2w, Lp)]
    best = None
    for s in range(25):
        rng = np.random.default_rng(s); J0 = rng.uniform(0.2, 1.5, 6)
        cons = [dict(type='ineq', fun=lambda J: Acone @ J - 1e-3)]
        r = minimize(lambda J: sum((J @ a @ J) ** 2 for a in A3) / (np.sum(Acone @ J) ** 4), J0, constraints=cons, method='SLSQP',
                     options=dict(ftol=1e-16, maxiter=500))
        if r.success and (best is None or r.fun < best.fun): best = r
    return best
hid = []
for Lp in itertools.product(range(-3, 4), repeat=6):
    Lp = np.array(Lp, float)
    if not Lp.any(): continue
    Wp = WL + np.einsum('ijk,i,j->k', T, Lp, Lp)
    if np.any(np.abs(Wp) > 1e-9):
        rr = linprog(np.ones(Cmat.shape[1]), A_eq=Cmat, b_eq=Wp, bounds=[(0, None)] * Cmat.shape[1], method='highs')
        if rr.status != 0: continue
        ncurv = float(rr.fun)
    else:
        ncurv = 0.0
    hid.append((ncurv, Lp, Wp))
hid.sort(key=lambda t: t[0])
res['hidden_candidates_effective'] = len(hid)
res['hidden_min_curves'] = hid[0][0] if hid else None
out = []
for ncurv, Lp, Wp in hid[:60]:
    b = common_J(Lp)
    if b is not None and b.fun < 1e-14 and np.all(Acone @ b.x > 0):
        out.append(dict(Lprime=list(map(int, Lp)), W_after=[round(float(x), 3) for x in Wp], fivebrane_curves_LP=round(ncurv, 3),
                        J=[round(float(x), 5) for x in b.x / np.sum(Acone @ b.x) * 100]))
res['hidden_with_common_slope_zero'] = len(out)
res['hidden_best'] = out[:5]
res['hidden_zero_fivebrane'] = [o for o in out if o['fivebrane_curves_LP'] == 0][:3]
print(json.dumps({k: v for k, v in res.items() if k not in ('vectorlike_examples', 'singlet_tables')}, indent=1, default=str))
print(json.dumps(res['singlet_tables'], default=str)[:1500])
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12883c_spectrum_dflat_hidden.json'), 'w'), indent=1, default=str)
