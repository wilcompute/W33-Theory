"""Pass 12998, part 2.  Rules for the turning angle t at point 2.  Triangle invariant D = <1|2><2|3><3|1> = |..|(1 + a e^{it}), a = f tan(th12) tan(th23).
 Rule A: exchange of a CP-odd scalar coupled to Im D gives -(Im D)^2, minimum at exactly 90 deg.  Rule B: largest enclosed flux (arg D) at fixed sides, cos t = -a.  Rule C: CP-even energies, Re D: 0 or 180 deg.
 (a) fits with rule B, with and without equal down sizes; (b) minimum of A cos t - B a sin^2 t: how large may the CP-even term be?"""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12997_loops as L, toe_pass12996_sizes as S
R = json.load(open(os.path.join(ROOT, "data", "toe_pass12997_refit.json"))); out = {}
for i in (12, 4):
    a = S.args(i); z0 = np.array(R[f"{i}_0.6_6.0e+16_1"]["z"])
    for free in (0, 1):
        def f(u):
            A = u[2] * math.tan(u[0]) * math.tan(u[1]); t = np.sign(a[3]) * math.acos(max(-1, min(1, -A))); return L.res(u[:13], (a[0], a[1], a[2], t), None, .6, 6e16, 1., eq=u[13] if free else 0.)
        r = least_squares(f, np.r_[z0, [-.05] * free], x_scale="jac", max_nfev=50, diff_step=1e-5); r = least_squares(f, r.x, x_scale="jac", max_nfev=25, diff_step=1e-4); u = r.x; A = u[2] * math.tan(u[0]) * math.tan(u[1]); out[f"{i}_areamax_{free}"] = dict(chi2=2 * r.cost, dof=4 - free, a=A, angle=math.degrees(math.acos(-A)), eq=float(u[13]) if free else 0.); print(i, "largest-flux rule, equal sizes", "free" if free else "imposed", out[f"{i}_areamax_{free}"], "base turn", math.degrees(a[3]), flush=True)
t = np.radians(np.linspace(0, 180, 180001)); tol = {}
for x in (0, .02, .05, .1, .3, 1.): tol[x] = float(np.degrees(t[np.argmin(2 * x * np.cos(t) - np.sin(t) ** 2)]))
out["tolerance"] = tol; print("CP-even / (2 x CP-odd) strength -> angle", tol)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12998_angle.json"), "w"), indent=1)
