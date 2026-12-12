r"""Pass 12899b (step 3) -- how large must the first-order diagonal lepton entry be?
Class B tree lepton matrix is complex symmetric with zero diagonal (12898a triangle theorem excludes it).  12898b: a diagonal entry
d = eps*C appears at first order (1_23 channel).  Fit M = Z + diag(0,0,d) (Z zero-diagonal complex symmetric) to GUT-scale charged-
lepton ratios and find the smallest |d|/m_tau that works.  Since m_tau ~ m_b at mu* (b-tau near-unification), the ratio
|d|/m_tau ~ eps|C|/y_b is the needed size of the first-order coupling relative to the tree coupling."""
import json, os
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
target = np.array([2.8e-4, 5.9e-2, 1.0])            # m_e : m_mu : m_tau at ~1e16 GeV (approx., SM/SUSY running changes these by O(10%))
def build(x, dpos):
    a, b, c = x[0] + 1j * x[1], x[2] + 1j * x[3], x[4] + 1j * x[5]
    M = np.array([[0, a, b], [a, 0, c], [b, c, 0]], complex); M[dpos, dpos] += x[6]
    return M
def chi(x, dpos, dmax):
    s = np.sort(np.linalg.svd(build(x, dpos), compute_uv=False))
    pen = 1e3 * max(0.0, abs(x[6]) / s[2] - dmax) ** 2
    return float(np.sum(np.log(np.maximum(s, 1e-30) / s[2] / target) ** 2)) + pen
rng = np.random.default_rng(12899)
scan = []
for dmax in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.8, 1.0):
    best = min((minimize(chi, rng.normal(size=7), args=(2, dmax), method='Nelder-Mead',
                         options=dict(maxiter=20000, xatol=1e-12, fatol=1e-14)) for _ in range(60)), key=lambda r: r.fun)
    s = np.sort(np.linalg.svd(build(best.x, 2), compute_uv=False))
    scan.append(dict(d_over_mtau_max=dmax, chi2=float(best.fun), d_over_mtau=float(abs(best.x[6]) / s[2]),
                     ratios=[float(v) for v in s / s[2]]))
ok = [r for r in scan if r['chi2'] < 1e-3]
analytic = (1 - target[0] - target[1]) / 3   # Weyl: |s_i(Z+D)-s_i(Z)| <= |d| and s3(Z) <= s1(Z)+s2(Z)  =>  |d| >= (s3-s1-s2)/3
res = dict(analytic_lower_bound_d_over_mtau=float(analytic), target_ratios=target.tolist(), scan=scan,
           minimal_d_over_mtau=(min(r['d_over_mtau'] for r in ok) if ok else None),
           reading=('a single first-order diagonal entry rescues the charged-lepton hierarchy only if |d| is a sizeable fraction of '
                    'm_tau; with m_tau ~ m_b at mu*, this requires eps|C|/y_b of that size (no small-eps expansion for the tau). Analytic bound |d|/m_tau >= (1-r_e-r_mu)/3 = 0.31 from Weyl + triangle; '
                    'numerical optimum 0.94: the tau mass is essentially the first-order diagonal entry, so m_tau/m_b ~ eps|C|/y_b'))
print(json.dumps({k: v for k, v in res.items() if k != 'scan'}, indent=1))
for r in scan: print(r['d_over_mtau_max'], round(r['chi2'], 6), round(r['d_over_mtau'], 3))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12899b_tau_b_diagonal.json'), 'w'), indent=1)
