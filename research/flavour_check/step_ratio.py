"""Pass 13049.  Data-allowed band of the S step ratio kappa = log(S1/S2) / log(S0/S1) (free fit: 0.970; equal steps kappa = 1 gave chi2
19.4 in Pass 13031).  Full running model; log S2 = log S1 - kappa (log S0 - log S1) imposed, all else refitted from the published point
and perturbed starts."""
import json, math, sys
import numpy as np
from scipy.optimize import least_squares
import independent as I
best = json.load(open("independent_fit.json"))[0][1]; p0 = np.array(best["p"]); xu, sp = best["xu"], best["sp"]
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
out = {}
for kappa in [float(k) for k in sys.argv[1:]]:
    def full(z, k=kappa): return np.r_[z[0], z[1], z[1] - k * (z[0] - z[1]), z[2:]]
    def res(z):
        try:
            r = I.residuals(full(z), xu, sp); return r if np.all(np.isfinite(r)) else np.full(13, 1e3)
        except Exception: return np.full(13, 1e3)
    z0 = np.r_[p0[0], p0[1], p0[3:]]; xs = np.r_[XS[0], XS[1], XS[3:]]; fits = []
    rng = np.random.default_rng(3)
    for s in range(3):
        z = z0 if s == 0 else z0 + rng.normal(0, .05, len(z0)) * xs * 10
        b = least_squares(res, z, x_scale=xs, diff_step=1e-5, max_nfev=150); fits.append(2 * b.cost)
    out[kappa] = min(fits); print(kappa, round(min(fits), 3), flush=True)
    json.dump(out, open("step_ratio_%s.json" % "_".join(sys.argv[1:]), "w"), indent=1)
