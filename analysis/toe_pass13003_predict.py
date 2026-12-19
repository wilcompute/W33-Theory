"""Pass 13003, part 1.  Predictions to be frozen: flux rule, ONE phase convention (phases referred to point 1, which makes <1|3> real as the right angle needs, and is used for the neutrino sizes).  Versions 3 and 12; alpha input: PDG average, rho rho only, none.  Errors from the fit."""
import json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass13001_threshold as H, toe_pass12999_triangle as T, toe_pass13001_check as Ck
from toe_pass12995_real import delta
out = {}; i = int(sys.argv[1]); d = json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_0.5.json")))["split_c1_flux"]; _, a = H.start(i); x = np.array(d["x"]); sg = np.sign(x[15]); ru = lambda v: np.r_[v, sg * math.acos(-v[2] * math.tan(v[0]) * math.tan(v[1]))]; IA = H.NAM.index("alpha")
def obs(v):
    z = ru(v); r, V, U, m, o = H.model(z, *a, 0, full=True); K = H.run(Ck.mats(z, *a, 0), .6, 6e16); q = Ck.nums(K); J = (V[0, 1] * V[1, 2] * V[0, 2].conj() * V[1, 1].conj()).imag; s = T.tri(V); return np.array([s[2], s[1], s[0], delta(U, o), 1e3 * m.sum(), 1e3 * m[0], q[7], o[0], o[1], o[2], abs(V[2, 0] / V[2, 1]), math.degrees(abs(z[15])), J * 1e5])
N = ["gamma", "alpha", "sin2beta", "delta_lepton", "sum_meV", "m1_meV", "mbb_meV", "s12sq", "s13sq", "s23sq", "Vtd/Vts", "angle", "J_quark_at_vprime_e-5"]
for nm, (al, ea) in dict(PDG=(None, None), rhorho=(92.6, 4.6), none=(90, 1e6)).items():
    def g(v):
        r, V, *_ = H.model(ru(v), *a, 0, full=True)
        if al: r = r.copy(); r[IA] = (T.tri(V)[1] - al) / ea
        return r
    b = least_squares(g, x[:15], x_scale="jac", max_nfev=40, diff_step=1e-5); b = least_squares(g, b.x, x_scale="jac", max_nfev=20, diff_step=1e-4); C = np.linalg.pinv(b.jac.T @ b.jac); G = np.array([(obs(b.x + h) - obs(b.x - h)) / 2e-4 for h in 1e-4 * np.eye(15)]); e = np.sqrt(np.diag(G.T @ C @ G)); p = obs(b.x); dof = 8 - (nm == "none"); out[nm] = dict(chi2=2 * b.cost, dof=dof, p=float(chi2.sf(2 * b.cost, dof)), pred={k: [float(u), float(w)] for k, u, w in zip(N, p, e)}, x=b.x.tolist()); print(i, nm, f"chi2 {2*b.cost:.1f}/{dof} p {out[nm]['p']:.2f}", {k: f"{u:.3f}+-{w:.3f}" for k, u, w in zip(N, p, e)}, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", f"toe_pass13003_predict_{i}.json"), "w"), indent=1)
