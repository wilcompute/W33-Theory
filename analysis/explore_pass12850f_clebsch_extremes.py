r"""Pass 12850f -- extremal Higgs directions of the topological Yukawa Y(h)_ij = tau(3_i, 3'_j, h), h in the 4 of A5.
Find all minimisers of sigma2/sigma1 (= 1/4) and maximisers of sigma3/sigma1, their A5 orbits (stabiliser orders) and whether
they lie on the massless locus det Y = 0 (the Clebsch diagonal cubic)."""
import json, os
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12850_cup_trilinear.py')).read().split('# ---- the massless locus')[0]
src = src.replace("print(json.dumps(res, indent=1))", "").replace("json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12850_cup_trilinear.json'), 'w'), indent=1)", "")
exec(src)
R4 = {x: B4.T @ reps[x] @ B4 for x in A5}
sv = lambda h: np.linalg.svd(np.einsum('abc,c->ab', T334, h / np.linalg.norm(h)), compute_uv=False)
def collect(fun, n=300):
    sols = []
    for t in range(n):
        r = minimize(lambda h: fun(sv(h)), rng.normal(size=4), method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14, maxiter=6000))
        h = r.x / np.linalg.norm(r.x)
        if r.fun < best_val(fun) + 1e-7:
            if not any(min(np.linalg.norm(h - s), np.linalg.norm(h + s)) < 1e-4 for s in sols): sols.append(h)
    return sols
_best = {}
def best_val(fun):
    if fun not in _best:
        _best[fun] = min(minimize(lambda h: fun(sv(h)), rng.normal(size=4), method='Nelder-Mead',
                                  options=dict(xatol=1e-12, fatol=1e-14, maxiter=6000)).fun for _ in range(100))
    return _best[fun]
f_min21 = lambda s: s[1] / s[0]
f_max31 = lambda s: -s[2] / s[0]
out = {}
for name, f in (('min_s2_over_s1', f_min21), ('max_s3_over_s1', f_max31)):
    sols = collect(f)
    h = sols[0]
    stab = sum(1 for x in A5 if min(np.linalg.norm(R4[x] @ h - h), np.linalg.norm(R4[x] @ h + h)) < 1e-5)
    orbit = []
    for x in A5:
        g = R4[x] @ h
        if not any(min(np.linalg.norm(g - s), np.linalg.norm(g + s)) < 1e-5 for s in orbit): orbit.append(g)
    s_ = sv(h)
    out[name] = dict(value=round(float(abs(best_val(f))), 8), distinct_directions_found=len(sols), A5_orbit_size=len(orbit),
                     stabiliser_order_mod_sign=stab, singular_values_normalised=[round(float(x / s_[0]), 6) for x in s_],
                     on_clebsch=bool(abs(np.linalg.det(np.einsum('abc,c->ab', T334, h))) < 1e-12))
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(ROOT, 'data', 'explore_pass12850f_clebsch_extremes.json'), 'w'), indent=1)
