r"""Pass 12896b (step 1) -- non-abelian (rank-2 extension) hidden bundles for the 45 vector-like models: necessary conditions.
Hidden E = non-split extension 0 -> L' -> E -> L'^-1 -> 0 (SU(2) structure, c2(E) = -L'^2 as for the split sum).  Instead of slope
zero it needs: mu(L') < 0 at the common J (sign of L' is free since W' depends on L'^2), Ext^1(L'^-1, L') = H^1(X, 2L') != 0
(forced lower bound > 0), and W' = W + L'^2 effective (MILP over line curves).  Stability of the extension away from a wall is
NOT proved here; these are necessary conditions (cf. Anderson-Gray-Lukas-Ovrut stability walls)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12895a_hidden_wide_search.py')).read().split("stats = []; models = []")[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12895a_hidden_wide_search.py'), '__name__': 'x'}
exec(src, g)
found, T, c2, Cmat, hid, LL, HA, locus_samples = (g[k] for k in ('found', 'T', 'c2', 'Cmat', 'hid', 'LL', 'HA', 'locus_samples'))
milp, LinearConstraint, Bounds = g['milp'], g['LinearConstraint'], g['Bounds']
def _find(ns, key, depth=0):
    if key in ns: return ns[key]
    if depth < 4 and isinstance(ns.get('g'), dict): return _find(ns['g'], key, depth + 1)
    raise KeyError(key)
X_cohom = _find(g, 'X_cohom')
out = []
for f in found:
    if not f['bianchi_necessary']: continue
    Js = locus_samples(f['L'][0], f['L'][1], n=30)
    if len(Js) < 3: out.append(dict(L=f['L'], samples=len(Js))); continue
    W = c2 + 0.5 * sum(np.einsum('ijk,i,j->k', T, np.array(L, float), np.array(L, float)) for L in f['L'])
    Wp = W[None, :] + LL
    pair_ok = np.all(Wp @ Js.T >= -1e-9, axis=1)
    slopes = np.einsum('nij,mi,mj->nm', HA, Js, Js)
    nonzero_somewhere = np.abs(slopes).max(1) > 1e-9
    cand = np.where(pair_ok & nonzero_somewhere)[0]
    hit = None; checked = 0
    for idx in cand[np.argsort(np.abs(Wp[cand]).sum(1))][:300]:
        lo, hi = X_cohom(2 * hid[idx])
        if lo[1] <= 0: continue
        exact = bool(np.abs(Wp[idx]).max() < 1e-9)
        if not exact:
            mr = milp(np.ones(Cmat.shape[1]), constraints=LinearConstraint(Cmat, Wp[idx], Wp[idx]), integrality=np.ones(Cmat.shape[1]), bounds=Bounds(0, 300))
            checked += 1
            if mr.status != 0: continue
        hit = dict(hidden_Lprime=[int(a) for a in hid[idx]], h1_2Lprime_lower=int(lo[1]), exact=exact); break
    out.append(dict(L=f['L'], samples=int(len(Js)), pairing_ok=int(pair_ok.sum()), candidates=int(len(cand)), hit=hit))
res = dict(models=len(out), with_hidden_extension_candidate=sum(1 for o in out if o.get('hit')),
           exact_cancellation=sum(1 for o in out if o.get('hit') and o['hit']['exact']), details=out[:10])
print(json.dumps({k: v for k, v in res.items() if k != 'details'}, indent=1)); print(json.dumps([o for o in out if o.get('hit')][:3], default=str))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12896b_hidden_extension.json'), 'w'), indent=1, default=str)
