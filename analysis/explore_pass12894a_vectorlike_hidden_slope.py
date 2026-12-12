r"""Pass 12894a (step 1) -- complete the |c1| <= 4 vector-like balanced models: hidden bundle slope-zero at the SAME Kaehler class.
For the 45 vector-like triples passing the necessary Bianchi bound (12893d), list hidden L' + L'^-1 (L' in [-3,3]^6) with
W' = c2(X) - c2(V) + L'^2 effective (MILP over line curves) or zero, and solve L1.J^2 = L2.J^2 = L'.J^2 = 0 at maximal ample
margin (SLSQP with equality constraints, Newton polish).  A model passes if margin > 0 and relative slope residuals < 1e-12."""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12893d_vectorlike_box4.py')).read().split("# ---- hidden-sector rescue")[0]
src = src.replace("print(json.dumps({k: v for k, v in res.items() if k != 'examples'}, indent=1)); print(json.dumps(res['examples'][:3]))", "")
src = src.replace("json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12893d_vectorlike_box4.json'), 'w'), indent=1, default=str)", "")
g = {'__file__': os.path.join(HERE, 'explore_pass12893d_vectorlike_box4.py'), '__name__': 'x'}
exec(src, g)
found, T, c2, Acone, Cmat, Smp = (g[k] for k in ('found', 'T', 'c2', 'Acone', 'Cmat', 'Smp'))
milp, LinearConstraint, Bounds = g['milp'], g['LinearConstraint'], g['Bounds']
rng = np.random.default_rng(128941)
def refine(Ls):
    As = [np.einsum('ijk,i->jk', T, np.array(L, float)) for L in Ls]
    eqs = [dict(type='eq', fun=lambda x, A=A: (x[:6] @ A @ x[:6]) / np.sum(Acone @ x[:6]) ** 2) for A in As]
    eqs += [dict(type='ineq', fun=lambda x: Acone @ x[:6] - x[6] * np.sum(Acone @ x[:6])), dict(type='eq', fun=lambda x: np.sum(Acone @ x[:6]) - 100.0)]
    best = None
    for s in range(20):
        x0 = Smp[rng.integers(len(Smp))]; x0 = x0 / np.sum(Acone @ x0) * 100
        r = minimize(lambda x: -x[6], np.concatenate([x0, [0.0]]), method='SLSQP', constraints=eqs, options=dict(maxiter=800, ftol=1e-15))
        if r.success and (best is None or r.x[6] > best.x[6]): best = r
    if best is None: return None
    J = best.x[:6]
    for _ in range(30):
        F = np.array([J @ A @ J for A in As]); Jac = np.array([2 * A @ J for A in As]); J = J - np.linalg.pinv(Jac) @ F
    vol = J @ np.einsum('ijk,k->ij', T, J) @ J
    return dict(margin=float(np.min(Acone @ J) / np.sum(Acone @ J)), resid=max(float(abs(J @ A @ J) / abs(vol)) for A in As), J=J)
hid = np.array([v for v in itertools.product(range(-3, 4), repeat=6) if any(v)], float)
LL = np.einsum('ijk,ni,nj->nk', T, hid, hid)
models = []
for f in found:
    if not f['bianchi_necessary']: continue
    W = c2 + 0.5 * sum(np.einsum('ijk,i,j->k', T, np.array(L, float), np.array(L, float)) for L in f['L'])
    Wp = W[None, :] + LL
    order = np.argsort(np.abs(Wp).sum(1))                      # try small residual classes first
    best = None; tried = 0
    for idx in order:
        if tried >= 60: break
        exact = bool(np.abs(Wp[idx]).max() < 1e-9)
        if not exact:
            mr = milp(np.ones(Cmat.shape[1]), constraints=LinearConstraint(Cmat, Wp[idx], Wp[idx]), integrality=np.ones(Cmat.shape[1]), bounds=Bounds(0, 200))
            if mr.status != 0: continue
            ncurves = float(mr.fun)
        else: ncurves = 0.0
        tried += 1
        r = refine([f['L'][0], f['L'][1], hid[idx]])
        if r and r['margin'] > 1e-5 and r['resid'] < 1e-12:
            best = dict(L=f['L'], cohom=f['cohom'], hidden=[int(a) for a in hid[idx]], fivebrane_curves=ncurves, exact=exact,
                        margin=r['margin'], resid=r['resid'], J=[round(float(v), 5) for v in r['J'] / np.sum(Acone @ r['J']) * 100])
            break
    if best: models.append(best)
res = dict(candidates=sum(1 for f in found if f['bianchi_necessary']), complete_models=len(models),
           exact_fivebrane_free=sum(1 for m in models if m['exact']),
           min_fivebrane_curves=min((m['fivebrane_curves'] for m in models), default=None), models=models[:10])
print(json.dumps({k: v for k, v in res.items() if k != 'models'}, indent=1)); print(json.dumps(res['models'][:2], default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12894a_vectorlike_hidden_slope.json'), 'w'), indent=1, default=str)
