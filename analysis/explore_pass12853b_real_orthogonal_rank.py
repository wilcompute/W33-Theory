r"""Pass 12853b -- real orthogonal rank of the Witting orthogonality graphs.
Complex rank is 4 (the Witting rays); realification gives a real orthogonal representation in R^8 (hermitian-orthogonal =>
real-orthogonal), the E8/RP^7 apparition (Waegell-Aravind arXiv:1701.06512).  For d = 4..8 minimise sum (v_i.v_j)^2 over
orthogonal pairs of real unit vectors in R^d (faithfulness monitored: largest |cos| over non-orthogonal pairs < 1).
Also: a greedy irreducible core of the minimal 32-ray set that is still not realisable in R^4 (numerical)."""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850h_KS_planes.py')).read().split('others = [t for t in T')[0]
exec(src)
mins = [sorted(c) for c in cands if not colourable(sorted(c))]
def fit(nodes, d, starts, seed=0, tol=1e-18):
    idx = {v: i for i, v in enumerate(nodes)}; n = len(nodes)
    pairs = np.array([(idx[u], idx[v]) for u, v in itertools.combinations(nodes, 2) if adj[u, v]])
    if len(pairs) == 0: return 0.0, 0.0
    rng = np.random.default_rng(seed)
    def f(x):
        V = x.reshape(n, d); nr = np.linalg.norm(V, axis=1, keepdims=True); U = V / nr
        dd = np.sum(U[pairs[:, 0]] * U[pairs[:, 1]], axis=1)
        return float(np.sum(dd ** 2))
    best = (np.inf, None)
    for s in range(starts):
        r = minimize(f, rng.normal(size=n * d), method='L-BFGS-B', options=dict(maxiter=30000, ftol=1e-20, gtol=1e-14))
        if r.fun < best[0]: best = (r.fun, r.x)
        if best[0] < tol: break
    V = best[1].reshape(n, d); U = V / np.linalg.norm(V, axis=1, keepdims=True); G = np.abs(U @ U.T)
    non = [G[i, j] for i, j in itertools.combinations(range(n), 2) if not adj[nodes[i], nodes[j]]]
    return float(best[0]), float(max(non) if non else 0)
res = {}
c = mins[0]; nodes32 = sorted({r for t in c for r in bt[t]})
for name, nodes in (('minimal_32', nodes32), ('all_40', list(range(40)))):
    res[name] = {}
    for d in (4, 5, 6, 7, 8):
        val, mx = fit(nodes, d, starts=30 if d > 4 else 60, seed=d)
        res[name][str(d)] = dict(residual=val, max_abs_cos_nonorth=round(mx, 6))
        print(name, d, val, mx, flush=True)
# greedy core in R^4
core = nodes32[:]
rng = np.random.default_rng(9); order = list(core); rng.shuffle(order)
for r_ in order:
    trial = [x for x in core if x != r_]
    val, _ = fit(trial, 4, starts=12, seed=len(trial))
    if val > 1e-6: core = trial
val, _ = fit(core, 4, starts=60, seed=99)
idx = {v: i for i, v in enumerate(core)}
res['R4_core'] = dict(rays=core, n_rays=len(core), residual=val,
                      n_orth_pairs=sum(1 for u, v in itertools.combinations(core, 2) if adj[u, v]),
                      bases_inside=sum(1 for b in bases if set(b) <= set(core)))
print(res['R4_core'])
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12853b_real_orthogonal_rank.json'), 'w'), indent=1)
