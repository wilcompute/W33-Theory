"""Pass 13003, part 6.  Are the sizes powers of one number?  Integers (u 7,3,0; d 2,2,0; e 4,1,0; nu -2,-1,0) read off in part 5, the same in versions 3 and 12.
 (a) unit fixed to ln 3: chance for random ratios; errors of the measured exponents; (b) joint fit with the 8 ratios replaced by q^integer: q = 3 (7 settings + flux rule for 18 independent numbers) and q free; phase center 1.   usage: script.py version"""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H, toe_pass12999_triangle as T
i = int(sys.argv[1]); _, a = H.start(i); x = np.array(json.load(open(os.path.join(ROOT, "data", f"toe_pass13003_predict_{i}.json")))["PDG"]["x"]); sg = np.sign(json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_0.5.json")))["split_c1_flux"]["x"][15]); ru = lambda v: np.r_[v, sg * math.acos(-v[2] * math.tan(v[0]) * math.tan(v[1]))]; out = {}
I0 = np.array([7, 3, 2, 2, 4, 1, -2, -1.]); rat = lambda z: np.array([z[3] - z[5], z[4] - z[5], z[6] - z[8], z[7] - z[8], z[11] - z[13], z[12] - z[13], -z[10], z[9] - z[10]])
r = rat(x); rg = np.random.default_rng(1); s3 = lambda r: float(np.mean(np.sin(math.pi * np.asarray(r) / math.log(3)) ** 2)); C = np.array([s3(r * np.exp(rg.normal(size=8) * .35)) for _ in range(20000)]); b = least_squares(lambda v: H.model(ru(v), *a, 0), x, x_scale="jac", max_nfev=12, diff_step=1e-4); Cv = np.linalg.pinv(b.jac.T @ b.jac); G = np.array([(rat(x + h) - rat(x - h)) / 2e-5 for h in 1e-5 * np.eye(15)]); er = np.sqrt(np.diag(G.T @ Cv @ G)) / math.log(3)
out["exponents"] = dict(value=(r / math.log(3)).tolist(), err=er.tolist(), score=s3(r), p_fixed_unit=float(np.mean(C <= s3(r)))); print(i, "exponents of 3:", np.round(r / math.log(3), 3).tolist(), "+-", np.round(er, 3).tolist(), "chance, unit fixed to 3:", out["exponents"]["p_fixed_unit"], flush=True)
def build(p, q, I): return ru(np.r_[p[:3], p[3] + I[0] * q, p[3] + I[1] * q, p[3], p[4] + I[2] * q, p[4] + I[3] * q, p[4], (I[7] - I[6]) * q, -I[6] * q, p[5] + I[4] * q, p[5] + I[5] * q, p[5], p[6]])
p0 = np.r_[x[:3], x[5], x[8], x[13], x[14]]
for nm in ("q=3", "q free"):
    f = (lambda p: H.model(build(p, math.log(3), I0), *a, 0)) if nm == "q=3" else (lambda p: H.model(build(p[:7], p[7], I0), *a, 0)); z = p0 if nm == "q=3" else np.r_[p0, math.log(3)]; best = None
    for t in range(4): c = H.solve(f, z + rg.normal(size=len(z)) * .05 * t); best = c if best is None or c.cost < best.cost else best
    R = f(best.x); n = 23 - 7 + 0 - (nm != "q=3") - 0; dof = 8 + 8 - (nm != "q=3"); out[nm] = dict(chi2=2 * best.cost, dof=dof, unit=float(math.exp(best.x[7])) if nm != "q=3" else 3., pulls=dict(zip(H.NAM, R.tolist())), x=best.x.tolist()); print(i, nm, f"chi2 {2*best.cost:.0f}/{dof} unit {out[nm]['unit']:.3f}", "rms relative error of the 22 inputs:", "pulls", {k: round(v, 1) for k, v in out[nm]["pulls"].items() if abs(v) > 2}, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13003_three_{i}.json"), "w"), indent=1)
