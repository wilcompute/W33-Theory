r"""Pass 12895a (step 1, widened) -- joint hidden slope zero for the 45 vector-like models, over ALL hidden L' in [-3,3]^6.
Necessary filters on samples J of the visible slope-zero locus (L1.J^2 = L2.J^2 = 0, ample): W'.J >= 0 (effective class pairs
non-negatively with ample J) and a sign change of L'.J^2 along the locus.  Survivors: MILP effectivity over line curves and the
three-equation slope solve at maximal ample margin (refine of 12894a)."""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12894a_vectorlike_hidden_slope.py')).read().split("hid = np.array(")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12894a_vectorlike_hidden_slope.py'), '__name__': 'x'}
exec(src, g)
found, T, c2, Acone, Cmat, Smp, refine = (g[k] for k in ('found', 'T', 'c2', 'Acone', 'Cmat', 'Smp', 'refine'))
milp, LinearConstraint, Bounds = g['milp'], g['LinearConstraint'], g['Bounds']
rng = np.random.default_rng(128951)
hid = np.array([v for v in itertools.product(range(-3, 4), repeat=6) if any(v)], float)
LL = np.einsum('ijk,ni,nj->nk', T, hid, hid)
HA = np.einsum('ijk,ni->njk', T, hid)                                # L'.J^2 = J^T HA J
def locus_samples(L1, L2, n=60):
    A1 = np.einsum('ijk,i->jk', T, np.array(L1, float)); A2 = np.einsum('ijk,i->jk', T, np.array(L2, float))
    out = []
    for s in range(n * 3):
        x0 = Smp[rng.integers(len(Smp))]
        r = minimize(lambda x: ((x @ A1 @ x) ** 2 + (x @ A2 @ x) ** 2) / np.sum(Acone @ x) ** 4, x0, method='SLSQP',
                     constraints=[dict(type='ineq', fun=lambda x: Acone @ x - 1e-3 * np.sum(Acone @ x))], options=dict(maxiter=300, ftol=1e-22))
        if r.fun < 1e-16 and np.all(Acone @ r.x > 0): out.append(r.x / np.sum(Acone @ r.x))
        if len(out) >= n: break
    return np.array(out)
stats = []; models = []
for f in found:
    if not f['bianchi_necessary']: continue
    Js = locus_samples(f['L'][0], f['L'][1])
    if len(Js) < 5: stats.append(dict(L=f['L'], samples=len(Js))); continue
    W = c2 + 0.5 * sum(np.einsum('ijk,i,j->k', T, np.array(L, float), np.array(L, float)) for L in f['L'])
    Wp = W[None, :] + LL
    pair_ok = np.all(Wp @ Js.T >= -1e-9, axis=1)
    slopes = np.einsum('nij,mi,mj->nm', HA, Js, Js)
    sign_ok = (slopes.min(1) < 0) & (slopes.max(1) > 0)
    surv = np.where(pair_ok & sign_ok)[0]
    st = dict(L=f['L'], samples=int(len(Js)), pairing_ok=int(pair_ok.sum()), sign_change=int(sign_ok.sum()), survivors=int(len(surv)))
    hit = None
    for idx in surv[:400]:
        exact = bool(np.abs(Wp[idx]).max() < 1e-9)
        if not exact:
            mr = milp(np.ones(Cmat.shape[1]), constraints=LinearConstraint(Cmat, Wp[idx], Wp[idx]), integrality=np.ones(Cmat.shape[1]), bounds=Bounds(0, 300))
            if mr.status != 0: continue
        r = refine([f['L'][0], f['L'][1], hid[idx]])
        if r and r['margin'] > 1e-5 and r['resid'] < 1e-12:
            hit = dict(hidden=[int(a) for a in hid[idx]], exact=exact, margin=r['margin']); break
    st['complete'] = hit; stats.append(st)
    if hit: models.append(dict(L=f['L'], cohom=f['cohom'], **hit))
res = dict(candidates=len(stats), complete_models=len(models), exact=sum(1 for m in models if m['exact']),
           total_survivors=int(sum(s.get('survivors', 0) for s in stats)), models=models[:10], stats=stats)
print(json.dumps({k: v for k, v in res.items() if k not in ('models', 'stats')}, indent=1)); print(json.dumps(models[:3]))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12895a_hidden_wide_search.json'), 'w'), indent=1, default=str)
