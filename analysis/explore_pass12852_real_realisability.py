r"""Pass 12852 -- are the minimal Kochen-Specker sets of the family torus realisable with REAL vectors?
Orthogonality hypergraph of a minimal set (8 disjoint bases of a coordinate plane minus a point, 32 rays) together with all
orthogonality relations among its rays.  Search real unit vectors in R^4 with v_i.v_j = 0 for every orthogonal pair (and the
same for the full 40-ray Witting set), minimising sum (v_i.v_j)^2 from many random starts; a zero with no two rays parallel
is a real realisation.  Hypothesis under test: complex numbers are essential (no real realisation)."""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
exec(src)
mins = [sorted(c) for c in cands if not colourable(sorted(c))]
def realise(nodes, starts=60, seed=0):
    idx = {v: i for i, v in enumerate(nodes)}; n = len(nodes)
    pairs = np.array([(idx[u], idx[v]) for u, v in itertools.combinations(nodes, 2) if adj[u, v]])
    rng = np.random.default_rng(seed)
    def f(x):
        V = x.reshape(n, 4); V = V / np.linalg.norm(V, axis=1, keepdims=True)
        d = np.sum(V[pairs[:, 0]] * V[pairs[:, 1]], axis=1); return float(np.sum(d ** 2))
    best = None
    for s in range(starts):
        r = minimize(f, rng.normal(size=4 * n), method='L-BFGS-B', options=dict(maxiter=20000, ftol=1e-16, gtol=1e-12))
        if best is None or r.fun < best[0]:
            V = r.x.reshape(n, 4); V = V / np.linalg.norm(V, axis=1, keepdims=True); best = (r.fun, V)
        if best[0] < 1e-20: break
    V = best[1]; G = np.abs(V @ V.T); np.fill_diagonal(G, 0)
    return dict(min_residual=float(best[0]), max_abs_cos_nonorth=float(max(G[i, j] for i, j in itertools.combinations(range(n), 2) if not adj[nodes[i], nodes[j]])),
                n_rays=n, n_orth_pairs=len(pairs))
res = {}
c = mins[0]; nodes = sorted({r for t in c for r in bt[t]})
res['minimal_set_32_rays'] = realise(nodes, starts=int(os.environ.get('NSTART', '60')))
res['full_40_rays'] = realise(list(range(40)), starts=40, seed=1)
# control: the 4 rays of one basis plus a second basis sharing nothing -- trivially realisable
res['control_two_bases'] = realise(sorted(bt[T[0]] | bt[T[1]]), starts=5, seed=2)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12852_real_realisability.json'), 'w'), indent=1)
