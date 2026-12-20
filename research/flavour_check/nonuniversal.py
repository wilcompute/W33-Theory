"""Pass 13022, part 3.  Do the data want unequal up couplings?  x_u -> x_u diag(1+e1, 1+e2, 1-e1-e2) in the up sector only.
In the running model the coupling enters run() as a scalar, so the deviation is applied through its exact tree-level equivalent:
M_U -> S diag(1+e)^-2 (X M^-1 X = S'^-1 for diagonal X and S).  Refit from the published best point; profile chi2 along each e."""
import json, math, sys, time
import numpy as np
from scipy.optimize import least_squares
import independent as I
best = json.load(open("independent_fit.json"))[0][1]; p0 = np.array(best["p"]); xu, sp = best["xu"], best["sp"]
orig = I.model
def model(p, xu, sp, c=3., s=1.):
    e = np.array([EPS[0], EPS[1], -EPS[0] - EPS[1]])
    M = np.exp(p[:3]); S = np.diag(M / M[0]); a = I.sh(np.array(p[4:7])); MU = S * M[0] @ np.diag((1 + e) ** -2.)
    MD = math.exp(p[7]) * M[0] * (S + I.sh(p[3]) * np.eye(3) + 1j * I.cross(a)); ME = math.exp(p[7] + p[8]) * M[0] * (c * S + s * I.circ(a * np.array([sp, 1, 1]))); xd = math.exp(p[9])
    C, x3, th = I.run(MU, MD, ME, xu, xd); return (*I.light(C["u"], C["d"], C["e"], x3), th, x3)
I.model = model
EPS = [0., 0.]
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
def fit(p, eps, free=False):
    global EPS
    if free:
        def f(z): EPS[:] = z[10:]; return I.residuals(z[:10], xu, sp)
        b = least_squares(f, np.r_[p, eps], x_scale=np.r_[XS, .01, .01], diff_step=1e-5, max_nfev=80); return 2 * b.cost, b.x
    EPS[:] = eps; b = least_squares(lambda z: I.residuals(z, xu, sp), p, x_scale=XS, diff_step=1e-5, max_nfev=60); return 2 * b.cost, b.x
if __name__ == "__main__":
    t = time.time(); c0, q0 = fit(p0, [0, 0]); print("universal chi2", c0, time.time() - t, flush=True)
    cf, qf = fit(q0, [0., 0.], free=True); print("free e chi2", cf, "e =", qf[10:], flush=True)
    prof = []
    for i in (0, 1):
        for e in (-.3, -.1, -.03, .03, .1, .3):
            v = [0., 0.]; v[i] = e; c, _ = fit(q0, v); prof.append((i, e, c)); print(i, e, round(c, 2), flush=True)
    json.dump(dict(universal=c0, free=cf, e_free=qf[10:].tolist(), profile=prof), open("nonuniversal.json", "w"), indent=1)
