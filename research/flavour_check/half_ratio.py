"""Pass 13100: singlet-only fit with fixed ratio r = M_D / M_U of the common part (1/2 if both partners sit on the same fibres), x_u free, several starts;
and chi2 against the lightest up-type partner mass M_3.  Trial points whose couplings leave the perturbative range get a flat penalty."""
import json, math, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
import u_only as U
B = json.load(open("u_only.json"))
def job(q):
    kind, val, sp, seed = q; o = next(o for c, o in B if o["xu"] == .6 and o["sp"] == sp); p = np.array(o["p"]); r = np.random.default_rng(seed); t0 = time.time()
    if kind == "r": p[9] += .5 * (math.log(val) - p[7]); p[7] = math.log(val)
    if seed: p[3:7] = p[3:7] * r.uniform(.6, 1.6, 4) * r.choice([-1, 1], 4); p[9] += r.normal(0, .4)
    def full(z):
        a = p.copy(); a[:2] = z[:2]; a[3:7] = z[2:6]; a[8] = z[6]; a[9] = z[7]
        if kind == "r": a[2] = z[9]
        else: a[7] = z[9]; a[2] = math.log(val)
        return a, math.exp(z[8])
    def f(z):
        a, x = full(z)
        if x > 1.2 or math.exp(a[9]) > 1.2 or abs(a[8]) > 4 or time.time() - t0 > 45: return np.full(13, 1e3)
        try: v = U.residuals(a, x, sp); return v if np.isfinite(v).all() else np.full(13, 1e3)
        except Exception: return np.full(13, 1e3)
    z = np.r_[p[:2], p[3:7], p[8], p[9], math.log(.6), p[2] if kind == "r" else p[7]]; sc = np.array([.1, .1, .003, .003, .006, .02, .1, .05, .05, .1])
    b = least_squares(f, z, x_scale=sc, diff_step=1e-5, max_nfev=40, loss="soft_l1", f_scale=10.); b = least_squares(f, b.x, x_scale=sc, diff_step=1e-5, max_nfev=30); a, x = full(b.x)
    return dict(kind=kind, value=val, sign=sp, chi2=2 * b.cost, xu=x, xd=math.exp(a[9]), k=math.exp(a[8]), M=np.exp(a[:3]).tolist(), mu=float(a[3]**3), a=(a[4:7]**3).tolist(), res=f(b.x).round(2).tolist())
if __name__ == "__main__":
    Q = [("r", r, -1, s) for r in (2e-4, 1e-3, .5) for s in range(6)] + [("M3", m, -1, 0) for m in (1e9, 1e11, 4e11, 6e11, 8e11, 1e12)]
    with Pool(8) as P: O = P.map(job, Q, chunksize=1)
    best = {}
    for o in O: k = (o["kind"], o["value"]); best[k] = o if k not in best or o["chi2"] < best[k]["chi2"] else best[k]
    for o in best.values(): print({k: (float("%.4g" % v) if isinstance(v, float) else v) for k, v in o.items()})
    json.dump(list(best.values()), open("half_ratio.json", "w"), indent=1, default=float)
