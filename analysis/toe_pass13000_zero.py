"""Pass 13000: sign choice 0, whose fit crashed (singular partner mass at a trial point).  Several shifted starts, failed evaluations penalised."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13000_joint as J
i = 0; q = J.R["0"]; o = np.array(q["overlaps"]); u, d = np.array(q["up"]), np.array(q["down"]); u12, d12 = np.array(J.R["12"]["up"]), np.array(J.R["12"]["down"]); tn = math.radians(q["turning"][1]); c1, c2, c3 = o; cc = c1 * c2 * math.cos(tn); disc = math.sqrt(max(0, cc ** 2 + c3 ** 2 - (c1 * c2) ** 2)); ss = math.sqrt((1 - c1 ** 2) * (1 - c2 ** 2)); roots = [v for v in ((-cc - disc) / ss, (-cc + disc) / ss) if 0 < v < 1]; print('f roots', (-cc - disc) / ss, (-cc + disc) / ss); f = roots[0]; n = np.array(q["chi2"][1]); nn = n[9:12] / n[9]; a = ((np.sign(u), np.sign(d)), np.sign(n[12:15]), np.sign(nn[1:]), 1)
def g(z):
    try: r = J.model(z, *a); return r if np.all(np.isfinite(r)) else np.full(22, 1e3)
    except (np.linalg.LinAlgError, ValueError, FloatingPointError): return np.full(22, 1e3)
best = None; rg = np.random.default_rng(0)
for sg in (1, -1):
    for k in range(3):
        x0 = np.r_[math.acos(c1), math.acos(c2), f, J.x12[3:6] + np.log(abs(u / u12)), J.x12[[6, 6, 7]] + np.log(abs(d / d12)), np.log(abs(nn[1:])), np.log(abs(n[12:15])) + J.x12[12] - math.log(31.), sg * tn] + rg.normal(size=15) * .01 * k
        b = least_squares(g, x0, x_scale="jac", max_nfev=60, diff_step=1e-5); b = least_squares(g, b.x, x_scale="jac", max_nfev=30, diff_step=1e-4); print(sg, k, "start", round(float(np.sum(g(x0) ** 2)), 1), "chi2", round(2 * b.cost, 2), "angle", round(math.degrees(abs(b.x[14])), 1), flush=True); best = b if best is None or b.cost < best.cost else best
json.dump(dict(chi2=2 * best.cost, angle=math.degrees(abs(best.x[14])), x=best.x.tolist(), pulls=dict(zip(J.NAM, g(best.x).tolist()))), open(os.path.join(ROOT, "data", "toe_pass13000_zero.json"), "w"), indent=1)
