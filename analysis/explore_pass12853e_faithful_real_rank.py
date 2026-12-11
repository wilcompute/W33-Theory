r"""Pass 12853e -- FAITHFUL real orthogonal rank of the minimal 32-ray Witting KS set and of all 40 rays: real unit vectors in R^d
with v_i.v_j = 0 for orthogonal pairs and |v_i.v_j| <= 0.95 for every non-orthogonal pair (no collapsing rays).  Penalised
least squares; d = 5..8.  (Unpenalised fits in d = 5..7 collapse non-orthogonal rays onto each other.)"""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12853b_real_orthogonal_rank.py')).read().split('res = {}')[0]
exec(src)
c = mins[0]; nodes32 = sorted({r for t in c for r in bt[t]})
def fit_faithful(nodes, d, starts, seed=0, cap=0.95, lam=10.0):
    idx = {v: i for i, v in enumerate(nodes)}; n = len(nodes)
    P = np.array([(idx[u], idx[v]) for u, v in itertools.combinations(nodes, 2) if adj[u, v]])
    Q = np.array([(idx[u], idx[v]) for u, v in itertools.combinations(nodes, 2) if not adj[u, v]])
    rng = np.random.default_rng(seed)
    def f(x):
        V = x.reshape(n, d); U = V / np.linalg.norm(V, axis=1, keepdims=True)
        a = np.sum(U[P[:, 0]] * U[P[:, 1]], axis=1); b = np.abs(np.sum(U[Q[:, 0]] * U[Q[:, 1]], axis=1))
        return float(np.sum(a ** 2) + lam * np.sum(np.maximum(0, b - cap) ** 2))
    best = (np.inf, None)
    for s in range(starts):
        r = minimize(f, rng.normal(size=n * d), method='L-BFGS-B', options=dict(maxiter=40000, ftol=1e-22, gtol=1e-15))
        if r.fun < best[0]: best = (r.fun, r.x)
        if best[0] < 1e-16: break
    V = best[1].reshape(n, d); U = V / np.linalg.norm(V, axis=1, keepdims=True)
    a = np.abs(np.sum(U[P[:, 0]] * U[P[:, 1]], axis=1)); b = np.abs(np.sum(U[Q[:, 0]] * U[Q[:, 1]], axis=1))
    return dict(objective=float(best[0]), max_orth_violation=float(a.max()), max_nonorth_cos=float(b.max()))
res = {}
for name, nodes in (('minimal_32', nodes32), ('all_40', list(range(40)))):
    res[name] = {}
    for d in (5, 6, 7, 8):
        r = fit_faithful(nodes, d, starts=25, seed=10 + d); res[name][str(d)] = r; print(name, d, r, flush=True)
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12853e_faithful_real_rank.json'), 'w'), indent=1)
