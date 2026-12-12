r"""Pass 12885f (step 3) -- which Kaehler-cone wall the slope-zero class approaches, and what the localisation formula allows.
Blesneag-Buchbinder-Constantin-Lukas-Palti (arXiv:1801.09645, eq. 2.11): G_IJ = -(3i t^i t^j / 2 kappa) Lambda_ijIJ with
kappa = d_ijk t^i t^j t^k and Lambda independent of the Kaehler moduli.  Hence ratios of matter Kaehler factors are ratios of
quadratic forms q_X(t) = t.Lambda_X.t; a ratio ~ 1/margin can occur only if some q_X vanishes on the nearby wall.
Here: at the common slope-zero, hidden-compatible J (12883d) list the line classes (27 + 27 curves l x pt, pt x l) of smallest
J-volume, the wall they define, and how the visible slopes/hidden slope behave as J moves to that wall along the slope-zero locus."""
import json, os, io, contextlib
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, 'explore_pass12882b_balanced_fast.py')).read().split('res[\'balanced_slope_zero_found\']')[0]
g = {'__file__': os.path.join(HERE, 'explore_pass12882b_balanced_fast.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, g)
T, Acone = g['T'], g['Acone']
d = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12883d_hidden_anomaly_free.json')))
best = d['results_top'][0]; J = np.array(best['J'], float)
cert = json.load(open(os.path.join(ROOT, 'data', 'explore_pass12882e_balanced_certificate.json')))['certificates']
Ls = [np.array(v, float) for v in cert[0]['L']]; Lp = np.array(best['Lprime'], float)
vols = Acone @ J; order = np.argsort(vols)
res = dict(J=best['J'], margin=best['margin'], smallest_curve_volumes=[round(float(vols[i] / vols.sum()), 6) for i in order[:6]],
           number_of_curves_at_min=int(np.sum(np.abs(vols - vols[order[0]]) < 1e-6 * vols.sum())))
kappa = float(np.einsum('ijk,i,j,k->', T, J, J, J)); res['kappa_J3'] = round(kappa, 6)
# push towards the wall along the slope-zero locus: minimise the smallest curve volume subject to slopes = 0 and J.J.J fixed
As = [np.einsum('ijk,i->jk', T, L) for L in (Ls[0], Ls[1], Lp)]
def wallpath(eps):
    cons = [dict(type='eq', fun=lambda x, A=A: x @ A @ x / (x @ np.einsum('ijk,k->ij', T, x) @ x) ** (2 / 3)) for A in As]
    cons += [dict(type='ineq', fun=lambda x: Acone @ x - eps * np.sum(Acone @ x)), dict(type='eq', fun=lambda x: np.einsum('ijk,i,j,k->', T, x, x, x) - kappa)]
    r = minimize(lambda x: np.min(Acone @ x) / np.sum(Acone @ x), J, constraints=cons, method='SLSQP', options=dict(maxiter=500, ftol=1e-14))
    return r
r = wallpath(1e-6)
x = r.x; v2 = Acone @ x
res['wall_reachable_on_slope_zero_locus'] = bool(r.success and np.min(v2) / np.sum(v2) < 1e-4)
res['min_curve_volume_fraction_reached'] = float(np.min(v2) / np.sum(v2))
res['criterion'] = ('hierarchy K_X/K_Y ~ 1/margin requires the BBCLP quadratic form q_X(t) = t.Lambda_X.t to vanish on this wall; '
                    'Lambda_X (harmonic data of each block-family field) is the remaining computation')
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12885f_kahler_wall.json'), 'w'), indent=1)
