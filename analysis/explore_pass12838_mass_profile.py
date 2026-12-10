r"""Pass 12838b -- is the quasi-degenerate spectrum forced?  Profile chi^2 of the CP-conserving Delta(54) texture against
the lightest/heaviest mass ratio rho (normal ordering, NuFIT 6.0 with SK theta23), by adding a stiff penalty on rho.
Report chi^2_min(rho) and the corresponding sum m_nu; find the smallest Sigma with chi^2 < chi^2_min + 4.
"""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
exec(open(os.path.join(HERE, "explore_pass12838_neutrino_fit.py")).read().split("data = {")[0])
rng = np.random.default_rng(3)
rows = []
for rho in (0.0, 0.2, 0.4, 0.5, 0.6, 0.65, 0.7, 0.8):
    best = None
    for perm in itertools.permutations(range(3)):
        def chi(x):
            s12, s13, s23, r, ev, U, dm31 = observables(x, perm, "normal")
            if dm31 <= 0: return 1e6
            a = np.abs(ev)
            pen = ((a[0] / a[2] - rho) / 0.005) ** 2
            return ((s12 - 0.3084) / 0.0069) ** 2 + ((s13 - 0.02195) / 0.0006) ** 2 + ((s23 - 0.470) / 0.015) ** 2 + \
                   ((r - 0.0298) / 0.0010) ** 2 + pen
        for _ in range(25):
            r0 = minimize(chi, rng.normal(scale=2, size=3), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-9, fatol=1e-10))
            if best is None or r0.fun < best[0]: best = (r0.fun, r0.x, perm)
    chi2, x, perm = best
    s12, s13, s23, r, ev, U, dm31 = observables(x, perm, "normal")
    scale = np.sqrt(2.513e-3 / abs(dm31)); m = np.abs(ev) * scale
    rows.append(dict(rho=rho, chi2=float(chi2), sum_m=float(m.sum())))
    print(rows[-1], flush=True)
res = dict(profile=rows)
cmin = min(r["chi2"] for r in rows)
ok = [r for r in rows if r["chi2"] < cmin + 4]
res["chi2_min"] = cmin; res["smallest_sum_within_2sigma"] = min(r["sum_m"] for r in ok)
print(res["chi2_min"], res["smallest_sum_within_2sigma"])
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12838_mass_profile.json"), "w"), indent=1)
