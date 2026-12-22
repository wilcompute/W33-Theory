"""Pass 13094: complete the 2 pi step to functions with modular symmetry and refit with the step fixed at each value.
 q: pure instanton at tau = i;  Delta: the weight-12 cusp form at tau = i, powers 0, 1, 2 (|Delta| (Im tau)^6 is invariant and Im tau = 1);
 h2: (eta(2 tau)/eta(tau))^24 at tau = i, the weight-0 generator for Gamma_0(2), exactly 2^-9;  others are controls."""
import json, math
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import independent as I
XS = np.r_[.1, .1, .003, .003, .006, .02, .1, .1, .05, .02]; Z0 = [o for o in json.load(open("nome_test.json")) if o["L"] == 3e16 and not o["fixed"]][0]["z"]
def eta(t): q = math.exp(-2 * math.pi * t); return math.exp(-math.pi * t / 12) * math.prod(1 - q**n for n in range(1, 60))
h = lambda p, t: (eta(p * t) / eta(t))**(24 / (p - 1)); STEPS = {"q(i) = exp(-2 pi)": 2 * math.pi, "Delta(i)": -24 * math.log(eta(1)), "h2(i) = 2^-9": -math.log(h(2, 1)), "h3(i)": -math.log(h(3, 1)), "h5(i)": -math.log(h(5, 1))}   # far controls (2^-6, 1/1728, hexagonal) are more than 30 errors away and are not refitted
def one(j):
    n, s = j; z0 = np.array(Z0); keep = np.array([i for i in range(10) if i != 1])
    def full(y): z = z0.copy(); z[keep] = y; z[1] = s; return z
    def res(y):
        z = full(y)
        try: r = I.residuals(np.r_[z[0], z[0] - z[1], z[0] - 2 * z[1], z[2:9]], z[9], 1)
        except Exception: r = np.full(13, 1e3)
        return np.where(np.isfinite(r), r, 1e3)
    b = least_squares(res, z0[keep], x_scale=XS[keep], diff_step=1e-5, max_nfev=9); return dict(name=n, step=s, chi2=2 * b.cost, xU=float(b.x[-1]))
if __name__ == "__main__":
    assert abs(h(2, 1) * 512 - 1) < 1e-12 and abs(eta(1) - math.gamma(.25) / (2 * math.pi**.75)) < 1e-12
    with Pool(8) as P: O = P.map(one, list(STEPS.items()), chunksize=1)
    for o in O: print("%-28s step %.4f chi2 %.2f x_U %.3f" % (o["name"], o["step"], o["chi2"], o["xU"]))
    json.dump(O, open("modular_step.json", "w"), indent=1)
