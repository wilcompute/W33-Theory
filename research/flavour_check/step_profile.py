"""Pass 13054.  Profile uncertainties of the two S log steps with the full running model: fix one step at a value, refit everything else
(including the other step), several starts.  Steps: step1 = log(S0/S1), step2 = log(S1/S2)."""
import json, sys
import numpy as np
from scipy.optimize import least_squares
import independent as I
best = json.load(open("independent_fit.json"))[0][1]; p0 = np.array(best["p"]); xu, sp = best["xu"], best["sp"]
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
which = sys.argv[1]; vals = [float(v) for v in sys.argv[2:]]; out = {}
for v in vals:
    def full(z):
        if which == "1": return np.r_[z[0], z[0] - v, z[0] - v - z[1], z[2:]]
        return np.r_[z[0], z[0] - z[1], z[0] - z[1] - v, z[2:]]
    s1, s2 = p0[0] - p0[1], p0[1] - p0[2]
    z0 = np.r_[p0[0], s2 if which == "1" else s1, p0[3:]]; xs = np.r_[XS[0], .1, XS[3:]]
    def res(z):
        try:
            r = I.residuals(full(z), xu, sp); return r if np.all(np.isfinite(r)) else np.full(13, 1e3)
        except Exception: return np.full(13, 1e3)
    rng = np.random.default_rng(5); fits = []
    for s in range(3):
        z = z0 if s == 0 else z0 + rng.normal(0, .05, len(z0)) * xs * 10
        b = least_squares(res, z, x_scale=xs, diff_step=1e-5, max_nfev=150); fits.append(2 * b.cost)
    out[v] = min(fits); print(which, v, round(min(fits), 3), flush=True)
    json.dump(out, open(f"step_profile_{which}.json", "w"), indent=1)
