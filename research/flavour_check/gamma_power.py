"""Which inputs limit the gamma prediction, and what future data can do.  Linear propagation around the independent best fit (gamma left out)."""
import json, math
import numpy as np
from scipy.optimize import least_squares
import independent as I
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]; N = ["u", "c", "t", "d", "s", "b", "e", "mu", "tau", "V_us", "V_cb", "V_ub"]
if __name__ == "__main__":
    b0 = json.load(open("independent_fit.json"))[0][1]; p0, sp = np.array(b0["p"]), b0["sp"]; f = lambda p: np.delete(I.residuals(p, .55, sp), 12); b = least_squares(f, p0, x_scale=XS, diff_step=1e-5, max_nfev=60); J = b.jac; g = lambda p: I.gamma(I.model(p, .55, sp)[3]); h = 1e-3 * XS; G = np.array([(g(b.x + e * h) - g(b.x - e * h)) / (2 * h[j]) for j, e in enumerate(np.eye(10))])
    def err(scale): W = np.diag(1 / np.array(scale)**2); C = np.linalg.inv(J.T @ W @ J); return math.sqrt(G @ C @ G), G @ C @ J.T @ W * np.array(scale)
    s0, part = err(np.ones(12)); O = dict(gamma=g(b.x), now=s0, parts=dict(zip(N, np.abs(part).tolist()))); print("gamma %.2f +- %.2f ; contributions:" % (O["gamma"], s0), {k: round(v, 2) for k, v in O["parts"].items()})
    for nm, sc in dict(quark_masses_half=[.5] * 6 + [1] * 6, Vub_half=[1] * 11 + [.5], both=[.5] * 6 + [1] * 5 + [.5], all_third=[1 / 3] * 12).items(): O[nm] = err(sc)[0]; print(nm, "+- %.2f" % O[nm])
    rng = np.random.default_rng(0); O["power"] = {}
    for lab, se, st in (("today", 2.3, s0), ("1 deg", 1., s0), ("0.5 deg, better masses", .5, O["both"]), ("0.35 deg, better masses", .35, O["both"])):
        tr = rng.normal(65.3, 1.3, 200000); m = tr + rng.normal(0, se, tr.size); z = abs(m - O["gamma"]) / math.hypot(se, st); O["power"][lab] = dict(excl3=float((z > 3).mean()), excl2=float((z > 2).mean())); print(f"{lab}: if the model is wrong and gamma follows the general CKM fit (65.3 +- 1.3), chance to exclude it at 3 sigma {100 * (z > 3).mean():.0f}%, at 2 sigma {100 * (z > 2).mean():.0f}%")
    json.dump(O, open("gamma_power.json", "w"), indent=1)
