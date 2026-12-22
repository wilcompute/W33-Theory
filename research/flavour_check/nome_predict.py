"""Pass 13093: what S = M (1, q, q^2) with q = exp(-2 pi) predicts when one input is left out, the top mass it implies, which inputs carry the
error of the free step, and how often a random step would lie as close to a simple multiple of pi."""
import json, math, os
from fractions import Fraction
import numpy as np
from scipy.optimize import least_squares
from multiprocessing import Pool
import independent as I
XS = np.r_[.1, .1, .003, .003, .006, .02, .1, .1, .05, .02]; NAMES = "u c t d s b e mu tau th12 th23 th13 delta".split(); T = json.load(open("nome_test.json"))
FREE = np.array([o for o in T if o["L"] == 3e16 and not o["fixed"]][0]["z"]); FIX = np.array([o for o in T if o["L"] == 3e16 and o["fixed"] and abs(o["fixed"] - 2 * math.pi) < 1e-9][0]["z"])
def one(job):
    drop, fixed = job; I.L = 3e16; z0 = FIX if fixed else FREE; keep = np.array([i for i in range(10) if not (fixed and i == 1)]); m = np.arange(13) != drop
    def allres(y):
        z = z0.copy(); z[keep] = y
        try: r = I.residuals(np.r_[z[0], z[0] - z[1], z[0] - 2 * z[1], z[2:9]], z[9], 1)
        except Exception: r = np.full(13, 1e3)
        return np.where(np.isfinite(r), r, 1e3)
    b = least_squares(lambda y: allres(y)[m], z0[keep], x_scale=XS[keep], diff_step=1e-5, max_nfev=20); C = np.linalg.pinv(b.jac.T @ b.jac); z = z0.copy(); z[keep] = b.x
    r, V, ye, th, x3 = I.residuals(np.r_[z[0], z[0] - z[1], z[0] - 2 * z[1], z[2:9]], z[9], 1, detail=True); o = dict(drop=int(drop), fixed=bool(fixed), chi2=2 * b.cost, xU=float(z[9]), xU_err=float(math.sqrt(C[-1, -1])), step=float(z[1]), gamma=I.gamma(V), x3=float(x3["u"]))
    if drop >= 0:
        J = np.array([(allres(b.x + d)[drop] - allres(b.x - d)[drop]) / (2 * d.max()) for d in np.diag(XS[keep] * 1e-3)]); o.update(pull=float(r[drop]), pull_err=float(math.sqrt(J @ C @ J)))
    if drop < 0 and not fixed: o["step_shift_per_sigma"] = {n: float(v) for n, v in zip(NAMES, -(C @ b.jac.T)[1])}
    return o
def near(d, S, lo=3., hi=10.):   # share of [lo, hi] closer than d to a member of S
    x = np.linspace(lo, hi, 700001); s = np.array(sorted(S)); i = np.clip(np.searchsorted(s, x), 1, len(s) - 1); return float((np.minimum(abs(x - s[i]), abs(x - s[i - 1])) < d).mean())
if __name__ == "__main__":
    with Pool(8) as P: O = P.map(one, [(-1, 0), (-1, 1), (0, 1), (1, 1), (2, 1), (9, 1), (10, 1), (11, 1), (12, 1), (0, 0), (1, 0)], chunksize=1)
    MT = json.load(open(os.path.join("..", "..", "data", "toe_pass13010_top.json"))); k = sorted((float(q.split(",")[1]), v) for q, v in MT.items() if q.startswith("45+")); mt = lambda x3: float(np.interp(x3 / .5138, *zip(*k)))
    for o in O: o["Mt"] = mt(o["x3"]); print("fixed 2pi" if o["fixed"] else "free     ", "drop", NAMES[o["drop"]] if o["drop"] >= 0 else "none", "chi2 %.2f x_U %.4f +- %.4f gamma %.2f M_t %.2f" % (o["chi2"], o["xU"], o["xU_err"], o["gamma"], o["Mt"]), "predicted - data = %.2f +- %.2f sigma" % (o["pull"], o["pull_err"]) if "pull" in o else "")
    print("shift of the step per +1 sigma of input:", {a: round(v, 4) for a, v in O[0]["step_shift_per_sigma"].items()})
    d = abs(O[0]["step"] - 2 * math.pi); fr = lambda n: {math.pi * float(Fraction(a, b)) for b in range(1, n + 1) for a in range(1, 40 * b)}
    N = {"multiples of 2 pi": near(d, {2 * math.pi * i for i in range(0, 8)}), "multiples of pi": near(d, {math.pi * i for i in range(0, 8)}), "multiples of pi/2": near(d, {math.pi * i / 2 for i in range(0, 16)}), "pi a/b, b<=4": near(d, fr(4)), "pi a/b, b<=6": near(d, fr(6)), "pi a/b b<=4, pi sqrt3 a/b, ln n<=30": near(d, fr(4) | {math.sqrt(3) * x for x in fr(4)} | {math.log(n) for n in range(2, 20000) if n <= 30 or n in (137, 1728, 744, 240, 248)})}
    print("distance", round(d, 4), "chance:", {a: round(v, 4) for a, v in N.items()}); json.dump(dict(fits=O, distance=d, chance=N), open("nome_predict.json", "w"), indent=1, default=float)
