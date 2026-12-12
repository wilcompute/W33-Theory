r"""Pass 12893d (step 3) -- search for 27bar sources among balanced triples with |c1| <= 4 (extends 12882b/12883c, |c1| <= 3).
Index -1 divisors in [-4,4]^6; balanced triples (L1+L2+L3 = 0); cohomology bounds per divisor by the del Pezzo algorithm +
Kuenneth + Koszul (pass 12882c); keep triples whose three bundles all have forced cohomology (0, 3+k_i, k_i, 0) with some k_i > 0
(vector-like 27 + 27bar pairs on a smooth free quotient); then slope zero in the ample cone and the necessary Bianchi bound."""
import json, os, io, contextlib, itertools
import numpy as np
from scipy.optimize import minimize, linprog, milp, LinearConstraint, Bounds
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882b_balanced_fast.py')).read().split("R = 3\n")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12882b_balanced_fast.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, g)
T, c2, Acone, X, Y, Q, Hcls = (g[k] for k in ('T', 'c2', 'Acone', 'X', 'Y', 'Q', 'Hcls'))
def surf_h(D, S):
    D = D.copy().astype(int); lines = S['line_cls']
    def chi(D): return 1 + (int(D @ Q @ D) + int(D @ Q @ Hcls)) // 2
    def h0(D):
        D = D.copy()
        for _ in range(400):
            if int(D @ Q @ Hcls) < 0: return 0
            neg = [l for l in lines if int(D @ Q @ l) < 0]
            if not neg: break
            D = D - neg[0]
        if not D.any(): return 1
        return chi(D)
    a = h0(D); c = h0(-Hcls - D); x = chi(D)
    return np.array([a, a + c - x, c])
def kun(ha, hb):
    out = np.zeros(5, int)
    for i in range(3):
        for j in range(3): out[i + j] += ha[i] * hb[j]
    return out
def X_cohom(L):
    a7, b7 = np.rint(X['K'] @ L[:3]).astype(int), np.rint(Y['K'] @ L[3:]).astype(int)
    hD = kun(surf_h(a7, X), surf_h(b7, Y)); hDm = kun(surf_h(a7 - Hcls, X), surf_h(b7 - Hcls, Y))
    lo = [max(0, hD[q] - hDm[q]) + max(0, hDm[q + 1] - hD[q + 1]) for q in range(4)]
    hi = [hD[q] + hDm[q + 1] for q in range(4)]
    return lo, hi
curves = []
for S_, off in ((X, 0), (Y, 3)):
    for l in S_['line_cls']:
        v = np.zeros(6); v[off:off + 3] = S_['K'].T @ Q @ l; curves.append(v)
Cmat = np.array(curves).T
R = 4
grid = np.array(list(itertools.product(range(-R, R + 1), repeat=6)), float)
cubs = np.einsum('ijk,ni,nj,nk->n', T, grid, grid, grid)
qi = (cubs / 6 + grid @ c2 / 12) / 3
sel = grid[np.abs(qi + 1) < 1e-9]
res = dict(box=R, index_minus1_divisors=int(len(sel)))
coh = {}
for v in sel:
    lo, hi = X_cohom(v); coh[tuple(np.round(v).astype(int))] = (lo, hi)
def forced_vl(k):
    lo, hi = coh[k]
    return lo == hi and lo[0] == 0 and lo[3] == 0 and lo[1] - lo[2] == 3
keys = list(coh)
good = [k for k in keys if forced_vl(k)]
gset = set(good)
res['forced_index_minus1_divisors'] = len(good)
res['forced_vectorlike_divisors'] = sum(1 for k in good if coh[k][0][2] > 0)
triples = []
for i in range(len(good)):
    for j in range(i + 1, len(good)):
        k3 = tuple(-a - b for a, b in zip(good[i], good[j]))
        if k3 in gset and k3 > good[j]: triples.append((good[i], good[j], k3))
res['forced_balanced_triples'] = len(triples)
vl = [t for t in triples if any(coh[k][0][2] > 0 for k in t)]
res['forced_balanced_triples_with_27bar'] = len(vl)
rng = np.random.default_rng(128934)
Smp = []
while len(Smp) < 2000:
    x = np.concatenate([X['H'], Y['H']]) + rng.normal(scale=0.7, size=6)
    if np.all(Acone @ x > 0): Smp.append(x)
Smp = np.array(Smp)
def signs(L):
    A = np.einsum('ijk,i->jk', T, np.array(L, float)); v = np.einsum('jk,nj,nk->n', A, Smp, Smp); return v.min() < 0 < v.max()
cand = [t for t in vl if all(signs(L) for L in t)]
res['with_sign_changing_slopes'] = len(cand)
found = []
for t in cand[:400]:
    A1 = np.einsum('ijk,i->jk', T, np.array(t[0], float)); A2 = np.einsum('ijk,i->jk', T, np.array(t[1], float))
    best = None
    for s in range(10):
        x0 = Smp[rng.integers(len(Smp))]
        f = lambda x: ((x @ A1 @ x) ** 2 + (x @ A2 @ x) ** 2) / np.sum(Acone @ x) ** 4
        r = minimize(f, x0, method='SLSQP', constraints=[dict(type='ineq', fun=lambda x: Acone @ x - 1e-3 * np.sum(Acone @ x))], options=dict(maxiter=400, ftol=1e-20))
        if best is None or r.fun < best.fun: best = r
    J = best.x
    if best.fun < 1e-14 and np.all(Acone @ J > 0):
        c2V = -0.5 * sum(np.einsum('ijk,i,j,k->', T, np.array(L, float), np.array(L, float), J) for L in t)
        W = c2 + 0.5 * sum(np.einsum('ijk,i,j->k', T, np.array(L, float), np.array(L, float)) for L in t)
        lp = linprog(np.ones(Cmat.shape[1]), A_eq=Cmat, b_eq=W, bounds=[(0, None)] * Cmat.shape[1], method='highs')
        milp_ok = None
        if lp.status == 0:
            mr = milp(np.ones(Cmat.shape[1]), constraints=LinearConstraint(Cmat, W, W), integrality=np.ones(Cmat.shape[1]), bounds=Bounds(0, 200))
            milp_ok = bool(mr.status == 0)
        found.append(dict(L=[[int(a) for a in k] for k in t], cohom=[[int(a) for a in coh[k][0]] for k in t],
                          bianchi_necessary=bool(c2 @ J - c2V >= -1e-9), bianchi_lp=bool(lp.status == 0), bianchi_integer=milp_ok,
                          pairs_on_quotient=[int(coh[k][0][2]) / 3 for k in t], margin=float(np.min(Acone @ J) / np.sum(Acone @ J))))
res['slope_zero_vectorlike_triples'] = len(found)
res['slope_zero_vectorlike_bianchi_ok'] = sum(1 for f in found if f['bianchi_necessary'])
res['bianchi_integer_effective'] = sum(1 for f in found if f['bianchi_integer'])
res['integral_pairs_on_quotient'] = sum(1 for f in found if f['bianchi_integer'] and all(float(p).is_integer() for p in f['pairs_on_quotient']))
good_models = [f for f in found if f['bianchi_integer']]
res['examples'] = sorted(good_models, key=lambda f: -f['margin'])[:6]
print(json.dumps({k: v for k, v in res.items() if k != 'examples'}, indent=1)); print(json.dumps(res['examples'][:3]))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12893d_vectorlike_box4.json'), 'w'), indent=1, default=str)
# ---- hidden-sector rescue: W + L'^2 effective (or zero) for some hidden L' in [-3,3]^6 ----
hid_grid = np.array([v for v in itertools.product(range(-3, 4), repeat=6) if any(v)], float)
LL = np.einsum('ijk,ni,nj->nk', T, hid_grid, hid_grid)
rescued = []
for f in found:
    if not f['bianchi_necessary']: continue
    W = c2 + 0.5 * sum(np.einsum('ijk,i,j->k', T, np.array(L, float), np.array(L, float)) for L in f['L'])
    Wp = W[None, :] + LL
    zero = np.where(np.abs(Wp).max(1) < 1e-9)[0]
    hit = None
    if len(zero): hit = ('exact', hid_grid[zero[0]])
    else:
        # cheap prefilter: pairing with a fixed ample class must be >= 0
        Jt = np.concatenate([X['H'], Y['H']]); ok = np.where(Wp @ Jt >= -1e-9)[0]
        for idx in ok[:3000]:
            mr = milp(np.ones(Cmat.shape[1]), constraints=LinearConstraint(Cmat, Wp[idx], Wp[idx]), integrality=np.ones(Cmat.shape[1]), bounds=Bounds(0, 200))
            if mr.status == 0: hit = ('effective', hid_grid[idx]); break
    if hit: rescued.append(dict(L=f['L'], cohom=f['cohom'], pairs_on_quotient=f['pairs_on_quotient'], hidden=[int(a) for a in hit[1]], kind=hit[0]))
res2 = dict(bianchi_necessary_candidates=sum(1 for f in found if f['bianchi_necessary']), hidden_rescued=len(rescued),
            exact_cancellation=sum(1 for r in rescued if r['kind'] == 'exact'), examples=rescued[:6])
print(json.dumps({k: v for k, v in res2.items() if k != 'examples'}, indent=1)); print(json.dumps(res2['examples'][:3]))
res.update(hidden_rescue=res2)
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12893d_vectorlike_box4.json'), 'w'), indent=1, default=str)
