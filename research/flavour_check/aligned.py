"""Pass 13024, part 3.  Vacuum alignment of the arrow: fit with a = (0, 0, a3) (one fixed point), i.e. CP violation only in the 1-2
block, and with a = (0, a2, a3), (a1, 0, a3).  Same model, running and inputs as independent.py; several starts from the best point
and from random points.  Leave-gamma-out prediction for the aligned fit."""
import json, math
import numpy as np
from scipy.optimize import least_squares
import independent as I
best = json.load(open("independent_fit.json"))[0][1]; p0 = np.array(best["p"]); xu, sp = best["xu"], best["sp"]
XS = np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]
def fit(mask, drop_gamma=False, starts=6):
    idx = [i for i in range(10) if mask[i]]
    def full(z): p = np.zeros(10); p[idx] = z; return p
    def res(z):
        try:
            r = I.residuals(full(z), xu, sp); r = np.delete(r, 12) if drop_gamma else r
            return r if np.all(np.isfinite(r)) else np.full(12 if drop_gamma else 13, 1e3)
        except Exception: return np.full(12 if drop_gamma else 13, 1e3)
    out = []
    rng = np.random.default_rng(4)
    for s in range(starts):
        z0 = p0[idx] * (1 if s == 0 else (1 + rng.normal(0, .05, len(idx))))
        try:
            b = least_squares(res, z0, x_scale=XS[idx], diff_step=1e-5, max_nfev=120); out.append((2 * b.cost, b.x))
        except Exception: pass
    c, z = min(out, key=lambda t: t[0]); r, V, ye, th, x3 = I.residuals(full(z), xu, sp, detail=True)
    return dict(chi2=c, n_par=len(idx), gamma=I.gamma(V), a=I.sh(full(z)[4:7]).tolist(), res=np.round(r, 2).tolist())
O = {}
for name, mask in {"free a": [1] * 10, "a=(0,a2,a3)": [1, 1, 1, 1, 0, 1, 1, 1, 1, 1], "a=(a1,0,a3)": [1, 1, 1, 1, 1, 0, 1, 1, 1, 1]}.items():
    O[name] = fit(mask); print(name, {k: v for k, v in O[name].items() if k != "res"}, flush=True)
O["a=(a1,0,a3), gamma left out"] = fit([1, 1, 1, 1, 1, 0, 1, 1, 1, 1], drop_gamma=True); print("a2=0, gamma out:", O["a=(a1,0,a3), gamma left out"]["gamma"], O["a=(a1,0,a3), gamma left out"]["chi2"])
O["a=(0,0,a3)"] = "V_cb = 0 identically: [a]x has (2,3) entry a1 and S is diagonal"
json.dump(O, open("aligned.json", "w"), indent=1, default=float)
