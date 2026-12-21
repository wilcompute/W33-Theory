"""Pass 13030, parts 1-2.  Refits with the full running model (independent.py), starting from the published best point.
(1) Clock-orbit up partners: up couplings x_u diag(p) with p = (1, 1, p3) (z0 on the curve |psi_0| = |psi_1|), down universal.  Tree-level
    equivalent M_U -> S diag(p)^-2 (Pass 13022 nonuniversal.py convention).  Scan p3.
(2) Democratic S: does the fit tolerate a much lighter top partner (S3 -> S3 / f, everything else refitted)?  If yes, the circulant
    limit delta = -sqrt3 phi (top partner massless, top fully direct) is allowed and the S hierarchy reduces to one small number."""
import json, math
import numpy as np
from scipy.optimize import least_squares
import independent as I
best = json.load(open("independent_fit.json"))[0][1]; p0 = np.array(best["p"]); xu, sp = best["xu"], best["sp"]
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
PROF = [1., 1., 1.]; S3F = [1.]
def model(p, xu, sp, c=3., s=1.):
    M = np.exp(p[:3]); M = M.copy(); M[2] = M[2] / S3F[0]
    S = np.diag(M / M[0]); a = I.sh(np.array(p[4:7])); MU = S * M[0] @ np.diag(np.array(PROF) ** -2.)
    MD = math.exp(p[7]) * M[0] * (S + I.sh(p[3]) * np.eye(3) + 1j * I.cross(a)); ME = math.exp(p[7] + p[8]) * M[0] * (c * S + s * I.circ(a * np.array([sp, 1, 1]))); xd = math.exp(p[9])
    C, x3, th = I.run(MU, MD, ME, xu, xd); return (*I.light(C["u"], C["d"], C["e"], x3), th, x3)
I.model = model
def fit(p, mask=None):
    idx = [i for i in range(10) if mask is None or mask[i]]
    def full(z): q = p.copy(); q[idx] = z; return q
    def res(z):
        try:
            r = I.residuals(full(z), xu, sp); return r if np.all(np.isfinite(r)) else np.full(13, 1e3)
        except Exception: return np.full(13, 1e3)
    b = least_squares(res, p[idx], x_scale=XS[idx], diff_step=1e-5, max_nfev=120); return 2 * b.cost, full(b.x)
if __name__ == "__main__":
  O = {"profile": [], "light_top_partner": []}
  c0, q0 = fit(p0); print("baseline", round(c0, 3), flush=True)
  for p3 in (.25, .5, 2., 4.):
      PROF[:] = [1, 1, p3]; c, _ = fit(q0); O["profile"].append((p3, c)); print("profile p3 =", p3, "chi2", round(c, 3), flush=True)
  PROF[:] = [1, 1, 1]
  for f in (3., 10., 100., 1000.):
      S3F[0] = f; mask = [1, 1, 0, 1, 1, 1, 1, 1, 1, 1]    # S3 itself held at the scaled value; the rest refitted
      c, q = fit(q0, mask); O["light_top_partner"].append((f, c)); print("top partner / ", f, "chi2", round(c, 3), flush=True)
  json.dump(O, open("clock_refit.json", "w"), indent=1)
