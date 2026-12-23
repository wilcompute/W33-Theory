"""Pass 13105: blind predictions with steps 2 pi and a3 = 2 exp(-2 pi/3); third-family-only mu; an S2 entry in position 13 (allowed by the aligning symmetry);
scale of the SU(4) stage that would remove the tau/bottom shift.  Setup of two_loop.py, x_u = g3."""
import json, math, os, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(HERE, "entries.py"), encoding="utf8").read().split("A3 = 2 *")[0], os.path.join(HERE, "entries.py"), "exec"), globals())
for old, new in (("t > math.log(1e14)", "t > LQ"), ("S = np.diag(M / M[0])", "S = np.diag(M / M[0]) + B13 * abs(M[1] / M[0]) * np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]])")):
    assert SRC.count(old) == 1, old; SRC = SRC.replace(old, new)
LQ, B13 = 99., 0.; exec(compile(SRC, os.path.abspath(__file__), "exec"), globals())
A3 = 2 * math.exp(-2 * math.pi / 3); NAMES = "u c t d s b e m l t12 t23 t13 dCP".split()
def job(q):
    global TAB, NF, TL, PS, LQ, B13, PAT
    tag, drop, lq, b13, pat = q; TAB, NF = table(True); TL, PS, LQ, B13, PAT = 1., lq > 0, math.log(lq) if lq else 99., b13, pat; xu = json.load(open(os.path.join(HERE, "two_loop.json")))["g"]["two"][1]; p = np.array(next(o for c, o in json.load(open(os.path.join(HERE, "u_only.json"))) if o["xu"] == .6 and o["sp"] == -1)["p"]); s = np.array([.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]); t0 = time.time()
    idx = [i for i in range(10) if not ("2pi" in tag and i in (1, 2)) and not ("a3" in tag and i == 6)]; p[6] = np.cbrt(A3) * np.sign(p[6]) if "a3" in tag else p[6]; D = [NAMES.index(d) for d in drop]
    def full(z):
        a = p.copy(); a[idx] = z
        if "2pi" in tag: a[1], a[2] = a[0] - 2 * math.pi, a[0] - 4 * math.pi
        return a
    def raw(z):
        if time.time() - t0 > 100: return np.full(13, 1e3)
        try: v = residuals(full(z), xu, -1)
        except Exception: return np.full(13, 1e3)
        return v if np.isfinite(v).all() else np.full(13, 1e3)
    def f(z): v = raw(z).copy(); v[D] = 0.; return v
    b = least_squares(f, p[idx], x_scale=s[idx], diff_step=1e-5, max_nfev=30); a = full(b.x); C = np.linalg.pinv(b.jac.T @ b.jac, rcond=1e-10); v = raw(b.x); out = dict(tag=tag, drop=drop, LQ=lq, b13=b13, mu=pat, chi2=2 * b.cost, npar=len(idx), k=math.exp(a[8]), a=sh(a[4:7]).tolist(), muval=sh(a[3]), steps=[a[0] - a[1], a[1] - a[2]], pred={})
    for d in D:
        J = np.array([(raw(b.x + np.eye(len(idx))[n] * 1e-3 * s[i])[d] - v[d]) / (1e-3 * s[i]) for n, i in enumerate(idx)]); out["pred"][NAMES[d]] = [v[d], math.sqrt(J @ C @ J)]
    return out
if __name__ == "__main__":
    I1, I3 = [1, 1, 1], [0, 0, 1]; Q = [("2pi a3", (d,), 0, 0, I1) for d in ("t12", "s", "d", "u", "t")] + [("2pi", ("t12",), 0, 0, I1), ("", ("t12",), 0, 0, I1), ("2pi a3", (), 0, 0, I3)] + [("2pi", (), 0, b, I1) for b in (1., -1., .3)] + [("", (), 0, b, I1) for b in (1., -1.)] + [("", (), l, 0, I1) for l in (1e12, 1e13)]
    with Pool(8) as P: O = P.map(job, Q, chunksize=1)
    for o in O: print({k: (np.round(v, 5).tolist() if isinstance(v, (list, float)) else v) for k, v in o.items() if k != "LQ" or v})
    json.dump(O, open(os.path.join(HERE, "predict.json"), "w"), indent=1, default=float)
