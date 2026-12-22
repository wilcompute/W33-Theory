"""Pass 13052, control: global starts for the non-Hermitian structured S (random-order-of-magnitude starts from independent.start),
for a few fixed angle draws and for the free-angle fit (14 parameters, an over-parametrised lower bound)."""
import json, math, sys
import numpy as np
from scipy.optimize import least_squares
import independent as I
import nonherm as N
I.FAST = True
best = json.load(open("independent_fit.json"))[0][1]; xu, sp = best["xu"], best["sp"]
XS = N.XS; rng = np.random.default_rng(11); O = {}
def gfit(model, nstart=40):
    I.model = model; out = []
    for _ in range(nstart):
        z0 = I.start(rng, xu)
        def res(z):
            try:
                r = I.residuals(z, xu, sp); return r if np.all(np.isfinite(r)) else np.full(13, 1e3)
            except Exception: return np.full(13, 1e3)
        try:
            b = least_squares(res, z0, x_scale=XS, diff_step=1e-5, max_nfev=200, loss="soft_l1", f_scale=10.)
            b = least_squares(res, b.x, x_scale=XS, diff_step=1e-5, max_nfev=300); out.append(2 * b.cost)
        except Exception: pass
    return min(out) if out else None
O["hermitian_global"] = gfit(N.orig_model); print("Hermitian, global starts:", O["hermitian_global"], flush=True)
for k in range(4):
    ang = (rng.uniform(0, math.pi / 2), rng.uniform(0, 2 * math.pi), rng.uniform(0, math.pi / 2), rng.uniform(0, 2 * math.pi))
    O[f"draw{k}"] = dict(angles=list(ang), chi2=gfit(N.make_model(ang))); print("draw", k, np.round(ang, 2), O[f"draw{k}"]["chi2"], flush=True)
    json.dump(O, open("nonherm_global.json", "w"), indent=1, default=float)
# free angles
def model_free(p, xu_, sp_, c=3., s=1.): return N.make_model(tuple(p[10:14]))(p[:10], xu_, sp_, c, s)
I.model = model_free; out = []
for _ in range(40):
    z0 = np.r_[I.start(rng, xu), rng.uniform(0, 1.5), rng.uniform(0, 6), rng.uniform(0, 1.5), rng.uniform(0, 6)]
    def res(z):
        try:
            r = I.residuals(z, xu, sp); return r if np.all(np.isfinite(r)) else np.full(13, 1e3)
        except Exception: return np.full(13, 1e3)
    try:
        b = least_squares(res, z0, x_scale=np.r_[XS, .1, .3, .1, .3], diff_step=1e-5, max_nfev=200, loss="soft_l1", f_scale=10.)
        b = least_squares(res, b.x, x_scale=np.r_[XS, .1, .3, .1, .3], diff_step=1e-5, max_nfev=300); out.append((2 * b.cost, b.x[10:].tolist()))
    except Exception: pass
O["free_angles"] = min(out, key=lambda t: t[0]) if out else None; print("free angles (overfit lower bound):", O["free_angles"], flush=True)
json.dump(O, open("nonherm_global.json", "w"), indent=1, default=float)
