"""Pass 13104: which entries of M_D/(r M1) = S + mu + i[a]x does the data need?  Same fit as two_loop.py (two loops, x_u = gauge coupling).
mu placed on chosen families; largest entry a3 fixed to 2 exp(-2 pi/3); Yukawa part of the running rescaled by 1.5% (size of the missing two-loop Yukawa terms)."""
import json, math, os, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); exec(compile(open(os.path.join(HERE, "two_loop.py"), encoding="utf8").read().split("def job(q)")[0], os.path.join(HERE, "two_loop.py"), "exec"), globals())
for old, new in (("(S + sh(p[3]) * np.eye(3)", "(S + sh(p[3]) * np.diag(PAT)"), ("CO = CO or loops()", "CO = CO or {a: {b: YS * c for b, c in v.items()} for a, v in loops().items()}")):
    assert SRC.count(old) == 1, old; SRC = SRC.replace(old, new)
PAT, YS = [1, 1, 1], 1.; exec(compile(SRC, os.path.abspath(__file__), "exec"), globals())
A3 = 2 * math.exp(-2 * math.pi / 3)
def job(q):
    global TAB, NF, TL, PAT, YS, CO
    pat, ys, tag, xu = q; TAB, NF = table(True); TL, PAT, YS, CO = 1., pat, ys, None; o = next(o for c, o in json.load(open(os.path.join(HERE, "u_only.json"))) if o["xu"] == .6 and o["sp"] == -1); best = None; s = np.array([.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]); t0 = time.time()
    for mult in ((1.,) if pat == [1, 1, 1] else (1., -1., 2., .3)):
        p = np.array(o["p"]); p[3] *= np.cbrt(mult); idx = [i for i in range(10) if not ("2pi" in tag and i in (1, 2)) and not ("a3" in tag and i == 6)]
        if pat == [0, 0, 0]: idx.remove(3)
        if "a3" in tag: p[6] = np.cbrt(A3) * np.sign(p[6])
        def full(z):
            a = p.copy(); a[idx] = z
            if "2pi" in tag: a[1], a[2] = a[0] - 2 * math.pi, a[0] - 4 * math.pi
            return a
        def f(z):
            if time.time() - t0 > 90: return np.full(13, 1e3)
            try: v = residuals(full(z), xu, -1)
            except Exception: return np.full(13, 1e3)
            return v if np.isfinite(v).all() else np.full(13, 1e3)
        b = least_squares(f, p[idx], x_scale=s[idx], diff_step=1e-5, max_nfev=30)
        if best is None or b.cost < best[0]: a = full(b.x); C = np.linalg.pinv(b.jac.T @ b.jac, rcond=1e-12); best = (b.cost, dict(mu=pat, yukawa=ys, tag=tag, xu=xu, chi2=2 * b.cost, npar=len(idx), steps=[a[0] - a[1], a[1] - a[2]], k=math.exp(a[8]), xd=math.exp(a[9]), r=math.exp(a[7]), muval=sh(a[3]), a=sh(a[4:7]).tolist(), a_err=[3 * a[i]**2 * math.sqrt(C[idx.index(i), idx.index(i)]) if i in idx else 0 for i in (4, 5, 6)], res=f(b.x).round(2).tolist()))
    return best[1]
if __name__ == "__main__":
    g = json.load(open(os.path.join(HERE, "two_loop.json")))["g"]["two"][1]; Q = [([1, 1, 1], 1., t, g) for t in ("", "a3", "2pi", "2pi a3")] + [(p, 1., "", g) for p in ([0, 0, 1], [0, 1, 0], [0, 1, 1], [0, 0, 0], [0, 1, -1])] + [([1, 1, 1], y, t, g) for y in (.985, 1.015) for t in ("", "2pi")]
    with Pool(8) as P: O = P.map(job, Q, chunksize=1)
    for o in O: print({k: (np.round(v, 5).tolist() if isinstance(v, (list, float)) else v) for k, v in o.items() if k != "res"})
    json.dump(O, open(os.path.join(HERE, "entries.json"), "w"), indent=1, default=float)
