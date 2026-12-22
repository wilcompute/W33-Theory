"""Pass 13099: singlet-only fit with the top coupling x_u free: chi2 as a function of two equal steps s (M = M1, M1 e^-s, M1 e^-2s)."""
import json, math
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
import u_only as U
B = json.load(open("u_only.json")); SC = np.array([.1, .003, .003, .006, .02, .1, .1, .05, .05, .02])
def job(q):
    s, sp = q; o = next(o for c, o in B if o["xu"] == .6 and o["sp"] == sp); p = o["p"]; free = s is None
    def f(z):
        a, b = (z[10], z[11]) if free else (s, s); return U.residuals(np.r_[z[0], z[0] - a, z[0] - a - b, z[1:8]], math.exp(z[8]), sp)
    z0 = np.r_[p[0], p[3:10], math.log(.6)]; z0 = np.r_[z0, ()] ; z0 = np.r_[z0[:9], 0.]; sc = SC
    if free: z0 = np.r_[z0, p[0] - p[1], p[1] - p[2]]; sc = np.r_[SC, .03, .03]
    b = None
    for dx in (0., .08):
        z = z0.copy(); z[8] += dx
        try: r = least_squares(f, z, x_scale=sc, diff_step=1e-5, max_nfev=25)
        except Exception: continue
        if b is None or r.cost < b.cost: b = r
    J = b.jac; keep = [i for i in range(J.shape[1]) if np.abs(J[:, i]).max() > 0]; C = np.linalg.pinv(J[:, keep].T @ J[:, keep]); e = dict(zip(keep, np.sqrt(np.diag(C)))); g = U.residuals(np.r_[b.x[0], b.x[0] - (b.x[10] if free else s), b.x[0] - (b.x[10] + b.x[11] if free else 2 * s), b.x[1:8]], math.exp(b.x[8]), sp, detail=True)
    return dict(step=s, sign=sp, chi2=2 * b.cost, xu=math.exp(b.x[8]), gamma=U.gamma(g[1]), steps=[float(b.x[10]), float(b.x[11])] if free else None, err=[float(e[10]), float(e[11])] if free else None, res=g[0].round(2).tolist())
if __name__ == "__main__":
    Q = [(None, 1), (None, -1)] + [(s, -1) for s in (6.05, 6.1, 6.15, 6.2, 6.25, 2 * math.pi)] + [(2 * math.pi, 1)]
    with Pool(7) as P: O = P.map(job, Q, chunksize=1)
    for o in O: print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in o.items()}, flush=True)
    json.dump(O, open("u_only_profile.json", "w"), indent=1)
