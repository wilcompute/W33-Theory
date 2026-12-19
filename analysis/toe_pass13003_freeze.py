"""Pass 13003, part 8.  Predictions with the four powers of 3 imposed (version 3, flux rule, phases from point 1): 11 settings for 18 independent numbers.  Each prediction also with its own input left out."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H, toe_pass12999_triangle as T, toe_pass13001_check as Ck
from toe_pass12995_real import delta
l3 = math.log(3); _, a = H.start(3); sg = np.sign(json.load(open(os.path.join(ROOT, "data", "toe_pass13001_threshold_3_0.5.json")))["split_c1_flux"]["x"][15]); ru = lambda v: np.r_[v, sg * math.acos(-v[2] * math.tan(v[0]) * math.tan(v[1]))]; B = lambda p: ru(np.r_[p[:3], p[4] + 7 * l3, p[3], p[4], p[6] + 2 * l3, p[5], p[6], p[7], 2 * l3, p[9] + 4 * l3, p[8], p[9], p[10]])
x = np.array(json.load(open(os.path.join(ROOT, "data", "toe_pass13003_point1.json")))["fit_6.0e+16"]["x"]); g = lambda p: H.model(B(p), *a, 0); DN = {"mc/mu": ("mc/mu", 502, .05), "ms/md": ("ms/md", 20.07, .018), "mb/ms": ("mb/ms", 49.24, .018), "mt/mc": ("mt/mc", 290, .05)}
def ob(p): z = B(p); r, V, U, m, o = H.model(z, *a, 0, full=True); t = T.tri(V); q = Ck.nums(H.run(Ck.mats(z, *a, 0), .6, 6e16)); v = dict(zip(H.NAM, r)); return np.array([t[2], t[1], t[0], delta(U, o), 1e3 * m.sum(), 1e3 * m[0], q[7], *o, *[c * math.exp(v[k] * e) for k, (_, c, e) in DN.items()]])
N = ["gamma", "alpha", "sin2beta", "delta_abs", "sum_meV", "m1_meV", "mbb_meV", "s12sq", "s13sq", "s23sq", "ratio_dm2", "mc/mu", "ms/md", "mb/ms(v')", "mt/mc(v')"]; out = {}
def go(drop): k = [j for j, n in enumerate(H.NAM) if n not in drop]; f = lambda p: g(p)[k]; b = least_squares(f, x, x_scale="jac", max_nfev=40, diff_step=1e-4); C = np.linalg.pinv(b.jac.T @ b.jac); J = np.array([(ob(b.x + h) - ob(b.x - h)) / 2e-4 for h in 1e-4 * np.eye(len(x))]); return 2 * b.cost, ob(b.x), np.sqrt(np.diag(J.T @ C @ J))
c, p, e = go(()); out["all"] = dict(chi2=c, pred={n: [float(u), float(w)] for n, u, w in zip(N, p, e)}); print("all data chi2", round(c, 1), {n: f"{u:.4g}+-{w:.2g}" for n, u, w in zip(N, p, e)}, "pulls", {n: round(float(v), 1) for n, v in zip(H.NAM, g(x)) if abs(v) > 1})
for nm, dr in (("gamma", ("gamma",)), ("alpha", ("alpha",)), ("s12sq", ("s12",)), ("s13sq", ("s13",)), ("s23sq", ("s23",)), ("ratio_dm2", ("r",)), ("mc/mu", ("mc/mu",)), ("ms/md", ("ms/md",)), ("mb/ms(v')", ("mb/ms",))):
    c, p, e = go(dr); j = N.index(nm); out["without_" + nm] = [float(p[j]), float(e[j]), c]; print(f"left out {nm}: {p[j]:.4g} +- {e[j]:.2g}  chi2 {c:.1f}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13003_freeze.json"), "w"), indent=1)
