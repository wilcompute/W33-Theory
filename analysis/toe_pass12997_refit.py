"""Pass 12997, part 2.  Does the main fit (14 settings for 18 numbers: right angle, equal down sizes, real sizes) survive the same loops?  Lepton sizes free.  Also: exponents of 3 with loops."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12997_loops as L, toe_pass12996_sizes as S
from toe_pass12995_real import delta
D = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_nufit7.json"))); J = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_joint.json"))); out = {}
def pred(z, a, x0, lam, on): U, m, o = L.res(z, a, None, x0, lam, on, True)[4]; k = 1e3 * np.sqrt(2.514e-3 / (m[2] ** 2 - m[0] ** 2)); return [float(v) for v in (delta(U, o), k * m.sum(), k * m[0], k * abs((U[0] ** 2 * m).sum()))]
for i in (12, 4):
    a = S.args(i); b = np.array(D[str(i)]["x"])
    for x0, lam, on in ((.6, 6e16, 0.), (.5, 6e16, 1.), (.6, 6e16, 1.), (.7, 6e16, 1.), (.6, 1.2e16, 1.)):
        sc = math.log(x0 ** 2 * L.VP / 1e11); z0 = np.r_[b[:3], b[3:6] + sc - math.log(L.YT), b[6:8] + sc - math.log(L.YB), b[8:10], np.log(np.abs(J[str(i)]["lepton"])) + sc - math.log(L.YTAU)]; f = lambda z: L.res(z, a, None, x0, lam, on)
        r = least_squares(f, z0, x_scale="jac", max_nfev=60, diff_step=1e-5); r = least_squares(f, r.x, x_scale="jac", max_nfev=30, diff_step=1e-4); z = r.x; e = (z[10:12] - z[[6, 6]] - z[12] + z[7]) / math.log(3); p = pred(z, a, x0, lam, on)
        out[f"{i}_{x0}_{lam:.1e}_{on:.0f}"] = dict(chi2=2 * r.cost, pred=p, exponents=e.tolist(), pulls=dict(zip(L.NAM, r.fun.tolist())), shape=[*np.degrees(z[:2]).tolist(), z[2]], z=z.tolist()); print(f"{i} x0={x0} lam={lam:.1e} loops={on:.0f}: chi2 {2*r.cost:.2f}/4  delta {p[0]:.1f} sum {p[1]:.2f} mbb {p[3]:.2f}  exponents {np.round(e,3)} angles {np.round(np.degrees(z[:2]),2)} f {z[2]:.3f}", {n: round(float(v), 1) for n, v in zip(L.NAM, r.fun) if abs(v) > 1}, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12997_refit.json"), "w"), indent=1, default=float)
