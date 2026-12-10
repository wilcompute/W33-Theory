r"""Pass 12838 -- the CP-conserving Delta(54) option: real neutrino texture m = a diag(phi) + b E(phi) (flavon triplet phi,
3 x 3 of Delta(27) has no singlet), charged leptons diagonal in the clock basis.  Fit (phi direction, b/a) to
s12^2 (NuFIT 6.0 x JUNO 0.3084 +- 0.0069), s13^2 = 0.02195 +- 0.0006, s23^2 (0.561 +- 0.0135 or 0.470 +- 0.015),
r = Dm21^2/|Dm31^2| = 0.0298 +- 0.0010, over all six charged-lepton row assignments, both orderings.
3 parameters, 4 observables.  For the best fits: absolute masses (scale from |Dm31^2| = 2.513e-3 eV^2), sum m_nu,
m_bb = |sum U_ei^2 m_i| (real m: CP parities from eigenvalue signs).
"""
import json, os, itertools
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
def M(phi, b):
    E = np.zeros((3, 3))
    for i, j in itertools.permutations(range(3), 2): E[i, j] = phi[3 - i - j]
    return np.diag(phi) + b * E
def observables(x, perm, ordering):
    phi = np.array([1.0, x[0], x[1]]); m = M(phi, x[2])
    ev, O = np.linalg.eigh(m)
    idx = np.argsort(np.abs(ev)); ev, O = ev[idx], O[:, idx]           # |m1| < |m2| < |m3| (normal)
    if ordering == "inverted":
        idx = [1, 2, 0]; ev, O = ev[idx], O[:, idx]                    # m3 lightest
    U = O[list(perm), :]
    s13 = U[0, 2] ** 2; c13 = 1 - s13
    s12 = U[0, 1] ** 2 / c13; s23 = U[1, 2] ** 2 / c13
    m2 = ev ** 2
    dm21 = m2[1] - m2[0]; dm31 = m2[2] - m2[0]
    r = dm21 / abs(dm31) if abs(dm31) > 0 else 1e9
    return s12, s13, s23, r, ev, U, dm31
data = {"SK": dict(s23=(0.470, 0.015)), "noSK": dict(s23=(0.561, 0.0135))}
res = {}
rng = np.random.default_rng(11)
for dname, dd in data.items():
    for ordering in ("normal", "inverted"):
        best = None
        for perm in itertools.permutations(range(3)):
            def chi(x):
                s12, s13, s23, r, ev, U, dm31 = observables(x, perm, ordering)
                if ordering == "normal" and dm31 <= 0: return 1e6
                if ordering == "inverted" and dm31 >= 0: return 1e6
                return ((s12 - 0.3084) / 0.0069) ** 2 + ((s13 - 0.02195) / 0.0006) ** 2 + \
                       ((s23 - dd["s23"][0]) / dd["s23"][1]) ** 2 + ((r - 0.0298) / 0.0010) ** 2
            for _ in range(60):
                r0 = minimize(chi, rng.normal(scale=2, size=3), method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-9, fatol=1e-10))
                if best is None or r0.fun < best[0]: best = (r0.fun, r0.x, perm)
        chi2, x, perm = best
        s12, s13, s23, r, ev, U, dm31 = observables(x, perm, ordering)
        scale = np.sqrt(2.513e-3 / abs(dm31))
        masses = np.abs(ev) * scale
        mbb = abs(np.sum(U[0, :] ** 2 * ev * scale))
        res[f"{dname}_{ordering}"] = dict(chi2=float(chi2), params=[float(v) for v in x], perm=list(perm),
                                         s12=float(s12), s13=float(s13), s23=float(s23), r=float(r),
                                         masses_eV=[float(v) for v in masses], sum_m_eV=float(masses.sum()), m_bb_eV=float(mbb))
        print(dname, ordering, round(chi2, 3), [round(v, 4) for v in masses], "sum", round(masses.sum(), 4), "mbb", round(mbb, 4), flush=True)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12838_neutrino_fit.json"), "w"), indent=1)
