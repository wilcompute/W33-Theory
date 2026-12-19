"""Pass 13000, part 8.  Rule B of Pass 12998 (fixed there, before these data): the triangle encloses the largest flux at fixed sides 1-2 and 2-3, cos t = -f tan(th12) tan(th23).  Tested with all observables on the two surviving sign choices, 14 settings for 22 numbers."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13000_joint as J, toe_pass12999_triangle as T
from toe_pass12995_real import delta
R = J.R; out = {}
def rule(z): return math.acos(-z[2] * math.tan(z[0]) * math.tan(z[1]))
for i in (12, 3):
    w = json.load(open(os.path.join(ROOT, "data", f"toe_pass13000_joint_{i}.json")))[f"{i}_center2_free"]; q = R[str(i)]; n = np.array(q["chi2"][1]); a = ((np.sign(q["up"]), np.sign(q["down"])), np.sign(n[12:15]), np.sign(n[10:12] / n[9]), 1); x = np.array(w["x"]); sg = np.sign(x[14])
    f0 = lambda z: J.model(z, *a); b = least_squares(f0, x, x_scale="jac", max_nfev=10, diff_step=1e-4); err = math.degrees(math.sqrt(np.linalg.pinv(b.jac.T @ b.jac)[14, 14]))
    g = lambda z: J.model(np.r_[z, sg * rule(z)], *a); c = least_squares(g, x[:14], x_scale="jac", max_nfev=40, diff_step=1e-5); c = least_squares(g, c.x, x_scale="jac", max_nfev=20, diff_step=1e-4); z = np.r_[c.x, sg * rule(c.x)]; r, V, (U, m, o) = J.model(z, *a, True); k = 1e3 * np.sqrt(2.514e-3 / (m[2] ** 2 - m[0] ** 2)); ex = 2 * c.cost - J.sm
    P = lambda y: np.array(T.tri(J.model(np.r_[y, sg * rule(y)], *a, True)[1])); G = np.array([(P(c.x + h) - P(c.x - h)) / 2e-4 for h in 1e-4 * np.eye(14)]); s = np.sqrt(np.diag(G.T @ np.linalg.pinv(c.jac.T @ c.jac) @ G))
    out[i] = dict(free_angle=math.degrees(abs(b.x[14])), free_err=err, free_chi2=2 * b.cost, flux_chi2=2 * c.cost, dof=8, p=float(chi2.sf(2 * c.cost, 8)), excess=ex, p_excess=float(chi2.sf(ex, 3)), rule_angle=math.degrees(rule(c.x)), angles=list(map(float, T.tri(V))), angles_err=s.tolist(), delta=float(delta(U, o)), sum=float(k * m.sum()), mbb=float(k * abs((U[0] ** 2 * m).sum())), x=z.tolist(), pulls=dict(zip(J.NAM, r.tolist())))
    print(i, {k_: (np.round(v, 3).tolist() if not isinstance(v, dict) else {p: round(e, 1) for p, e in v.items() if abs(e) > 1}) for k_, v in out[i].items() if k_ != "x"}, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13000_flux.json"), "w"), indent=1)
