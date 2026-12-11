r"""Pass 12882f -- exact slope-zero refinement and robustness for the balanced triples (12882e).
Newton refinement of L1.J^2 = L2.J^2 = 0 (minimum-norm steps in J, 6 unknowns, 2 equations) from the SLSQP points; then the
largest achievable ample margin: maximise t subject to (A_cone J)_l >= t * sum(A_cone J), L1.J^2 = L2.J^2 = 0 (SLSQP with equality
constraints, many starts).  A strictly positive maximal margin with residuals at machine precision certifies an open set of
Kaehler classes (inside the product ample cone) on which the split bundle is polystable with zero slopes."""
import json, os, io, contextlib
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882b_balanced_fast.py')).read().split('res[\'balanced_slope_zero_found\']')[0]
with contextlib.redirect_stdout(io.StringIO()):
    exec(src)
cert = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json')))['certificates']
res = {}
rng = np.random.default_rng(128826)
out = []
for c in cert:
    Ls = [np.array(v, float) for v in c['L']]
    A1 = np.einsum('ijk,i->jk', T, Ls[0]); A2 = np.einsum('ijk,i->jk', T, Ls[1])
    eqs = [dict(type='eq', fun=lambda x, A=A1: (x[:6] @ A @ x[:6]) / np.sum(Acone @ x[:6]) ** 2),
           dict(type='eq', fun=lambda x, A=A2: (x[:6] @ A @ x[:6]) / np.sum(Acone @ x[:6]) ** 2),
           dict(type='ineq', fun=lambda x: Acone @ x[:6] - x[6] * np.sum(Acone @ x[:6])),
           dict(type='eq', fun=lambda x: np.sum(Acone @ x[:6]) - 100.0)]
    best = None
    for s in range(30):
        x0 = Smp[rng.integers(len(Smp))]; x0 = x0 / np.sum(Acone @ x0) * 100
        r = minimize(lambda x: -x[6], np.concatenate([x0, [0.0]]), method='SLSQP', constraints=eqs, options=dict(maxiter=800, ftol=1e-15))
        if r.success and (best is None or r.x[6] > best.x[6]): best = r
    J = best.x[:6]
    # Newton polish of the two equations
    for _ in range(20):
        F = np.array([J @ A1 @ J, J @ A2 @ J]); Jac = np.array([2 * A1 @ J, 2 * A2 @ J])
        J = J - np.linalg.pinv(Jac) @ F
    res_rel = [float(abs(J @ A @ J) / (J @ np.einsum('ijk,k->ij', T, J) @ J)) for A in (A1, A2, np.einsum('ijk,i->jk', T, Ls[2]))]
    out.append(dict(L=c['L'], max_margin=round(float(np.min(Acone @ J) / np.sum(Acone @ J)), 5), relative_slope_residuals=[float(f'{x:.1e}') for x in res_rel],
                    J_over_H=[round(float(v), 4) for v in J / np.sum(Acone @ J) * 100]))
res['refined'] = out
res['all_strictly_ample_exact'] = all(o['max_margin'] > 1e-3 and max(o['relative_slope_residuals']) < 1e-12 for o in out)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12882f_slope_refinement.json'), 'w'), indent=1)
