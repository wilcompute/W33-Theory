"""Pass 12993, part 2: parity-EVEN local couplings (x_L = x_R), free ratio rho = s_d/s_u.  U partners sit in a 45, D partners in a 10, so a parity-even vev (singlet or 54) gives two unrelated real numbers.
 Which ratios fit, and what neutron EDM follows (two-loop formula of 2610.39697)?"""
import io, contextlib, json, math, os
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = {"__file__": os.path.join(ROOT, "analysis", "x.py")}; exec(open(os.path.join(ROOT, "analysis", "toe_pass12992_bl.py"), encoding="utf-8").read().split("fits = {}")[0], S); build, vals, signs, resid, edm, rg = (S[k] for k in ("build", "vals", "signs", "resid", "edm", "rg")); out = []
import itertools
for rho in (-4., -2., -1., -.5, -.25, 0., .25, 1.):
    b = (1e6,)
    for su, sd in itertools.product(signs, signs):
        for k in range(2):
            r = least_squares(resid, [math.radians(34.6) + rg.normal() * .01, math.radians(93) + rg.normal() * .08, math.radians(22) + rg.normal() * .08, (.045 if k else .03) / (1 + abs(rho))], args=((1, rho), su, sd), max_nfev=30, diff_step=1e-5)
            if 2 * r.cost < b[0] and build(r.x, (1, rho), su, sd) is not None: b = (float(2 * r.cost), r.x, su, sd)
    if len(b) < 2: continue
    row = dict(rho=rho, chi2=b[0], s_u=float(b[1][3]), angles=np.degrees(b[1][:3]).tolist(), dn=edm(b[1], (1, rho), b[2], b[3])); out.append(row); print(f"s_d/s_u = {rho:+.2f}: chi2 {b[0]:7.2f}  s_u {row['s_u']:+.4f}  angles {np.round(row['angles'], 1).tolist()}  d_n {row['dn']:.1e}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12993_even.json"), "w"), indent=1, default=float)
