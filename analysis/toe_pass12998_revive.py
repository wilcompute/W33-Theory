"""Pass 12998, part 1b.  Does the (9, -1/3, 1) lepton pattern return when the down sizes at points 1 and 2 may differ?  Loops on and off, all near exponents.  12 settings for 18 numbers -> 5 degrees of freedom."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12997_loops as L, toe_pass12996_sizes as S
R = json.load(open(os.path.join(ROOT, "data", "toe_pass12997_loops.json"))); out = {}
for i in (12, 4):
    a = S.args(i)
    for on in (0, 1):
        z0 = np.array(R[f"{i}_0.6_6.0e+16_{on}"]["z"])[:11]; f = lambda u: L.res(u[:11], a, (2, -1), .6, 6e16, float(on), eq=u[11]); r = least_squares(f, np.r_[z0, -.1], x_scale="jac", max_nfev=50, diff_step=1e-5); r = least_squares(f, r.x, x_scale="jac", max_nfev=25, diff_step=1e-4)
        out[f"{i}_{on}"] = dict(chi2=2 * r.cost, dof=5, eq=float(r.x[11]), pulls=dict(zip(L.NAM, r.fun.tolist()))); print(i, "loops", on, f"chi2 {2*r.cost:.2f}/5 d1/d2 = {math.exp(r.x[11]):.3f}", {n: round(float(q), 1) for n, q in zip(L.NAM, r.fun) if abs(q) > 1}, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12998_revive.json"), "w"), indent=1)
