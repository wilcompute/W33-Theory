"""Pass 13093: test S = M (1, q, q^2) with q = e^{-2 pi} fixed (nome of the square torus) against free eps, and its dependence on the
matching scale L and on the input errors.  Fits: free eps, eps = e^{-2pi}, at L = 1e16, 3e16, 1e17; also eps free with 2x errors."""
import json, math, sys
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import independent as I
XS = np.r_[.1, .1, .003, .003, .006, .02, .1, .1, .05, .02]; Z0 = [o for o in json.load(open("equal_steps.json")) if o["drop"] < 0][0]["z"]
def one(job):
    L, fixed = job; I.L = L; z0 = np.array(Z0); keep = np.array([i for i in range(10) if not (fixed and i == 1)])
    def full(y):
        z = z0.copy(); z[keep] = y
        if fixed: z[1] = fixed
        return z
    def res(y):
        z = full(y)
        try: r = I.residuals(np.r_[z[0], z[0]-z[1], z[0]-2*z[1], z[2:9]], z[9], 1)
        except Exception: r = np.full(13, 1e3)
        return np.where(np.isfinite(r), r, 1e3)
    b = least_squares(res, z0[keep], x_scale=XS[keep], diff_step=1e-5, max_nfev=14); z = full(b.x); C = np.linalg.pinv(b.jac.T@b.jac)
    _, V, ye, th, x3 = I.residuals(np.r_[z[0], z[0]-z[1], z[0]-2*z[1], z[2:9]], z[9], 1, detail=True)
    return dict(L=L, fixed=fixed, chi2=2*b.cost, step=float(z[1]), step_err=None if fixed else float(math.sqrt(C[1, 1])), xU=float(z[9]), gamma=I.gamma(V), M=math.exp(z[0]), z=z.tolist(), x3=float(x3["u"]), res=res(b.x).round(2).tolist())
if __name__ == "__main__":
    with Pool(8) as P: O = P.map(one, [(L, f) for L in (1e16, 3e16, 1e17) for f in (0, 2*math.pi)] + [(3e16, 6.2), (3e16, 6.35)], chunksize=1)
    for o in O: print("L %.0e  step %s  chi2 %.2f  x_U %.4f  gamma %.2f  M %.2e" % (o["L"], ("%.4f +- %.4f" % (o["step"], o["step_err"])) if o["step_err"] else "fixed %.4f" % o["step"], o["chi2"], o["xU"], o["gamma"], o["M"]))
    json.dump(O, open("nome_test.json", "w"), indent=1, default=float)
