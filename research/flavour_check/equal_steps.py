"""Pass 13093: partner matrix with equal steps, S = M(1, eps, eps^2), x_U free. 10 numbers (M, eps, mu, a(3), r, k, x_d, x_U), 13 observables.
Modes: fit | drop <index> (leave one observable out and predict it)."""
import json, math, sys
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import independent as I
XS = np.r_[.1, .1, .003, .003, .006, .02, .1, .1, .05, .02]
R = {r["xu"]: r for r in json.load(open("shape_scan.json"))}
NAMES = "u c t d s b e mu tau th12 th23 th13 delta".split()
def full(z): return np.r_[z[0], z[0]-z[1], z[0]-2*z[1], z[2:9]], z[9]
def res(z, mask=None):
    p, xu = full(z)
    try: r = I.residuals(p, xu, 1)
    except Exception: r = np.full(13, 1e3)
    r = np.where(np.isfinite(r), r, 1e3); return r if mask is None else r[mask]
def one(job):
    drop, seed = job; p = np.array(R[.485]["p"]); z = np.r_[p[0], (p[0]-p[2])/2, p[3:], .485]
    if seed: z = z + np.random.default_rng(seed).normal(0, .3, 10)*XS
    m = np.arange(13) != drop; b = least_squares(res, z, args=(m,), x_scale=XS, diff_step=1e-5, max_nfev=14)
    pr, V, ye, th, x3 = I.residuals(*full(b.x), 1, detail=True); C = np.linalg.pinv(b.jac.T@b.jac)
    J = np.array([(res(b.x+d)[drop]-res(b.x-d)[drop])/(2*d.max()) for d in np.diag(XS*1e-3)]) if drop >= 0 else None
    return dict(drop=int(drop), seed=seed, chi2=2*b.cost, z=b.x.tolist(), err=np.sqrt(np.diag(C)).tolist(), gamma=I.gamma(V), pull=float(pr[drop]) if drop >= 0 else None, pull_err=float(math.sqrt(J@C@J)) if drop >= 0 else None, res=pr.round(2).tolist(), x3=float(x3["u"]))
if __name__ == "__main__":
    I.CO = I.loops()
    jobs = [(-1, 0), (-1, 1), (-1, 2), (12, 0), (9, 0), (10, 0), (11, 0), (2, 0)]
    with Pool(8) as P: O = P.map(one, jobs, chunksize=1)
    for o in O: print(NAMES[o["drop"]] if o["drop"] >= 0 else "all", "chi2 %.2f gamma %.2f x_U %.4f +- %.4f eps %.3e M %.2e" % (o["chi2"], o["gamma"], o["z"][9], o["err"][9], math.exp(-o["z"][1]), math.exp(o["z"][0])), "" if o["pull"] is None else "predicted - data = %.2f +- %.2f sigma" % (o["pull"], o["pull_err"]))
    json.dump(O, open("equal_steps.json", "w"), indent=1, default=float)
