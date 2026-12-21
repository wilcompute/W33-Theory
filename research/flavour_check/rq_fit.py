"""Pass 13033, part 3 (review item).  M_Q = r_Q M_U instead of M_Q = M_U.  Approximation: the up Yukawa factor 2 x_u^2/M (U plus Q)
becomes (1 + 1/r_Q) x_u^2/M; running thresholds of Q stay at M_U.  All other parameters refitted from the best point."""
import json, re, types, math
import numpy as np
from scipy.optimize import least_squares
src = open("independent.py").read().replace('two = {"u": 2.,', 'two = {"u": TWO_U,')
I = types.ModuleType("indep_rq"); I.__dict__["TWO_U"] = 2.0; exec(compile(src.replace('if __name__ == "__main__":', 'if False:'), "independent_rq", "exec"), I.__dict__)
best = json.load(open("independent_fit.json"))[0][1]; p0 = np.array(best["p"]); xu, sp = best["xu"], best["sp"]
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]; O = []
for rq in (1., .25, .5, 2., 4.):
    I.TWO_U = 1 + 1 / rq
    def res(z):
        try:
            r = I.residuals(z, xu, sp); return r if np.all(np.isfinite(r)) else np.full(13, 1e3)
        except Exception: return np.full(13, 1e3)
    b = least_squares(res, p0, x_scale=XS, diff_step=1e-5, max_nfev=120); r, V, *_ = I.residuals(b.x, xu, sp, detail=True)
    O.append(dict(r_Q=rq, chi2=2 * b.cost, gamma=I.gamma(V))); print(O[-1], flush=True)
json.dump(O, open("rq_fit.json", "w"), indent=1, default=float)
