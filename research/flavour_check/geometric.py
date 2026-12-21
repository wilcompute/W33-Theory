"""Pass 13031, part 1.  In the clock basis S = diag(S0, S1, S2); the fitted ratios are 1.90e-3 and 2.25e-3.  Is an exactly geometric
sequence S_n = S0 eps^n (one parameter fewer; a Froggatt-Nielsen pattern in a U(1) clock charge) allowed?  Full running model,
log S2 = 2 log S1 - log S0 imposed, all else refitted from the published best point and from perturbed starts."""
import json, math
import numpy as np
from scipy.optimize import least_squares
import independent as I
best = json.load(open("independent_fit.json"))[0][1]; p0 = np.array(best["p"]); xu, sp = best["xu"], best["sp"]
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
def full(z): q = np.r_[z[0], z[1], 2 * z[1] - z[0], z[2:]]; return q
def res(z):
    try:
        r = I.residuals(full(z), xu, sp); return r if np.all(np.isfinite(r)) else np.full(13, 1e3)
    except Exception: return np.full(13, 1e3)
z0 = np.r_[p0[0], p0[1], p0[3:]]; xs = np.r_[XS[0], XS[1], XS[3:]]; out = []
rng = np.random.default_rng(2)
for s in range(4):
    z = z0 if s == 0 else z0 + rng.normal(0, .05, len(z0)) * xs * 10
    b = least_squares(res, z, x_scale=xs, diff_step=1e-5, max_nfev=150); out.append((2 * b.cost, b.x))
c, z = min(out, key=lambda t: t[0]); q = full(z); r, V, *_ = I.residuals(q, xu, sp, detail=True)
M = np.exp(q[:3]); O = dict(chi2=c, free_chi2=2.65, eps=float(M[1] / M[0]), gamma=I.gamma(V), residuals=np.round(r, 2).tolist(), starts=[o[0] for o in out])
print(json.dumps(O, default=float)); json.dump(O, open("geometric.json", "w"), indent=1, default=float)
