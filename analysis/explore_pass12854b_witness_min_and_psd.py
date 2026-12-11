r"""Pass 12854b -- (i) smallest set of Witting bases whose transition table already has rank 16 (=> real dimension >= 6);
(ii) real PSD factorisation of the full Witting table: real symmetric PSD states rho_u (trace 1) and effects B_v (PSD,
summing to the identity on each of the 40 bases) in R^{d x d} with Tr(rho_u B_v) = T_uv, for d = 6, 7, 8 (numerical,
penalised least squares).  Feasible d = 6 would make the real dimension exactly 6."""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
exec(src)
Tn = np.where(ov > 0.99, 1.0, np.where(ov > 0.2, 1 / 3, 0.0))
res = {}
B = [sorted(b) for b in bases]
best = None
for k in range(1, 7):
    found = None
    for combo in itertools.combinations(range(40), k):
        rays_ = sorted({r for i in combo for r in B[i]})
        if np.linalg.matrix_rank(Tn[np.ix_(rays_, rays_)], tol=1e-9) == 16: found = combo; break
    res.setdefault('rank16_search', {})[str(k)] = found is not None
    if found is not None:
        rays_ = sorted({r for i in found for r in B[i]})
        res['min_bases_for_rank16'] = k; res['example_bases'] = [B[i] for i in found]; res['example_rays'] = len(rays_)
        # are these bases pairwise disjoint / how do they intersect?
        res['example_pairwise_shared_rays'] = sorted({len(set(B[a]) & set(B[b])) for a, b in itertools.combinations(found, 2)})
        break
print(res, flush=True)
def psd_fit(d, starts=6, seed=0):
    rng = np.random.default_rng(seed); n = 40
    iu = np.triu_indices(d)
    def unpack(x):
        La = x[:n * d * d].reshape(n, d, d); Lb = x[n * d * d:].reshape(n, d, d)
        A = np.einsum('nij,nkj->nik', La, La); A = A / np.trace(A, axis1=1, axis2=2)[:, None, None]
        Bm = np.einsum('nij,nkj->nik', Lb, Lb)
        return A, Bm
    def f(x):
        A, Bm = unpack(x)
        P = np.einsum('uij,vji->uv', A, Bm)
        e1 = np.sum((P - Tn) ** 2)
        e2 = sum(np.sum((Bm[b].sum(0) - np.eye(d)) ** 2) for b in B)
        return float(e1 + e2)
    bestv = np.inf
    for s in range(starts):
        r = minimize(f, rng.normal(size=2 * n * d * d) * 0.5, method='L-BFGS-B', options=dict(maxiter=15000, ftol=1e-18, gtol=1e-12))
        bestv = min(bestv, r.fun)
        if bestv < 1e-14: break
    return bestv
res['real_psd_fit'] = {}
for d in (4, 5, 6, 7, 8):
    v = psd_fit(d, starts=4 if d >= 6 else 3, seed=d); res['real_psd_fit'][str(d)] = v; print('d', d, v, flush=True)
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854b_witness_min_and_psd.json'), 'w'), indent=1, default=str)
