"""Pass 13102: is the small coupling x_d common to down-type and lepton partners?  XR = x_e/x_d at 3e16 GeV free (the draft model has XR = 1), with k free or k = 1.
Also: difference of the two steps with its error (alignment field S1 S3 = c S2^2 gives ln c = step1 - step2), equal steps, and a fit without the tau mass that predicts it.  x_u = gauge coupling."""
import json, math, os, sys, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "u_only.py"), encoding="utf8").read().rsplit("if __name__ ==", 1)[0].replace("exec(compile(SRC, __file__, \"exec\"), globals())", "assert SRC.count('(\"e\", ME, xd)') == 1; SRC = SRC.replace('(\"e\", ME, xd)', '(\"e\", ME, xd * XR)'); XR = 1.\nexec(compile(SRC, __file__, \"exec\"), globals())")
exec(compile(SRC, os.path.abspath(__file__), "exec"), globals())
B = json.load(open("u_only.json"))
def job(q):
    global XR
    tag, x, sp = q; o = next(o for c, o in B if o["xu"] == .6 and o["sp"] == sp); p = np.r_[o["p"], 0.]; t0 = time.time(); s = np.array([.1, .1, .1, .003, .003, .006, .02, .1, .1, .05, .05])
    idx = [i for i in range(11) if not (i == 10 and "X" not in tag) and not (i == 8 and "k1" in tag) and not (i == 1 and "eq" in tag)]
    if "k1" in tag: p[8] = 0.
    def full(z):
        a = p.copy(); a[idx] = z
        if "eq" in tag: a[1] = (a[0] + a[2]) / 2
        return a
    def f(z):
        global XR
        a = full(z); XR = math.exp(a[10])
        if time.time() - t0 > 100: return np.full(13, 1e3)
        try: v = residuals(a[:10], x, sp)
        except Exception: return np.full(13, 1e3)
        if "notau" in tag: v = v.copy(); v[8] = 0.
        return v if np.isfinite(v).all() else np.full(13, 1e3)
    b = least_squares(f, p[idx], x_scale=s[idx], diff_step=1e-5, max_nfev=40); a = full(b.x); C = np.linalg.pinv(b.jac.T @ b.jac, rcond=1e-12); E = {i: math.sqrt(C[n, n]) for n, i in enumerate(idx)}; XR = math.exp(a[10]); r = residuals(a[:10], x, sp); out = dict(tag=tag, xu=x, sign=sp, chi2=2 * b.cost, sec=time.time() - t0, XR=XR, XR_err=E.get(10), k=math.exp(a[8]), k_err=E.get(8), xd=math.exp(a[9]), xd_relerr=E.get(9), r=math.exp(a[7]), diff=a[0] - 2 * a[1] + a[2], step=(a[0] - a[2]) / 2, res=r.round(2).tolist())
    if 1 in idx: v = np.zeros(len(idx)); v[idx.index(0)], v[idx.index(1)], v[idx.index(2)] = 1, -2, 1; out["diff_err"] = math.sqrt(v @ C @ v)
    if "notau" in tag: out["mtau_pred_over_obs"] = math.exp(.01 * r[8]); h = np.zeros(len(idx)); z0 = b.x.copy(); 
    if "notau" in tag:
        g = []
        for n, i in enumerate(idx):
            z = z0.copy(); d = 1e-3 * s[i]; z[n] += d; aa = full(z); XR = math.exp(aa[10]); g.append(.01 * (residuals(aa[:10], x, sp)[8] - r[8]) / d)
        out["mtau_relerr"] = math.sqrt(np.array(g) @ C @ np.array(g))
    return out
if __name__ == "__main__":
    g = json.load(open("gauge_xu.json"))["g"]; m = sum(g) / 2; Q = [(t, m, sp) for t in ("X", "Xk1", "notau", "") for sp in (-1, 1)] + [(t, x, -1) for t in ("eq", "") for x in g]
    with Pool(8) as P: O = P.map(job, Q, chunksize=1)
    for o in O: print({k: (float("%.4g" % v) if isinstance(v, float) else v) for k, v in o.items()})
    json.dump(O, open("tau_bottom.json", "w"), indent=1, default=float)
