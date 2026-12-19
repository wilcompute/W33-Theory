"""Pass 12991.  Non-universality from running.  Above all partners the coupling is universal; each partner a stops contributing below its mass M_a ~ 1/m_a.  One-loop doublet-leg terms (as in the SM: dY_d/dt contains -3/2 Y_u Y_u^+ Y_d):
   x_d -> x_d (1 + c_u sum_a ln(M_1/M_a) |u_a><u_a|),  x_u -> x_u (1 + c_d sum_a ln(M_1/M_a) |d_a><d_a|),  c_q = 3 x_q^2 / (32 pi^2); logs fixed by quark masses: ln(m_a/m_1).  Own-sector terms do not rotate.
 Parameters: three angles and c_u, c_d (only x_u, x_d).  Observables: V_us, V_cb, V_ub, V_td, sin(delta)."""
import itertools, json, math, os, sys
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = {"__file__": os.path.join(ROOT, "analysis", "x.py")}; exec(open(os.path.join(ROOT, "analysis", "toe_pass12989_triangle.py"), encoding="utf-8").read().split("sol = {}")[0], G)
W, sizes, sind, ru, rd, signs, rg = (G[k] for k in ("W", "sizes", "sind", "ru", "rd", "signs", "rg")); Lu, Ld = np.log(ru / ru[0]), np.log(rd / rd[0]); c1 = 3 / (32 * math.pi ** 2); obs = np.array([.225, .0435, .0039]); out = {"logs_up": Lu.tolist(), "logs_down": Ld.tolist()}
def eig(w, r, s):
    m = sizes(w, r, s)
    if m is None: return None
    e, u = np.linalg.eigh((w * m) @ w.conj().T); return u[:, np.argsort(-np.abs(e))]
def V_(x, cu, cd, su, sd):
    w = W(x); U, Dn = eig(w, ru, su), eig(w, rd, sd)
    for _ in range(2):
        if U is None or Dn is None: return None
        Xd = np.eye(3) + cu * (U * Lu) @ U.conj().T; Xu = np.eye(3) + cd * (Dn * Ld) @ Dn.conj().T; U, Dn = eig(np.linalg.solve(Xu, w), ru, su), eig(np.linalg.solve(Xd, w), rd, sd)
    return None if U is None or Dn is None else U.conj().T @ Dn
def vals(V): a = np.abs(V); return [a[0, 1], a[1, 2], a[0, 2], a[2, 0], abs(sind(V))]
def fit(cu, cd, n=3, seeds=None):
    best = (9e9, None, None)
    for su, sd in itertools.product(signs, signs):
        for k in range(n):
            def F(x):
                V = V_(x, cu, cd, su, sd)
                if V is None: return np.full(5, 200.)
                v = vals(V); return np.r_[np.log(np.maximum(v[:3], 1e-9) / obs) / [.01, .03, .05], math.log(v[3] / .0092) / .05, (v[4] - .91) / .05]
            r = least_squares(F, [math.radians(37) + rg.normal() * .2, math.radians(90) + rg.normal() * .4, rg.uniform(0, 3)], max_nfev=25, diff_step=1e-5)
            if 2 * r.cost < best[0]: best = (float(2 * r.cost), r.x.tolist(), vals(V_(r.x, cu, cd, su, sd)) if V_(r.x, cu, cd, su, sd) is not None else None)
    return best
rows = []
for xu2, xd2 in ((0, 0), (.56, 0), (1, 0), (1.5, 0), (2.2, 0), (1, 1), (1.5, 1.5), (-1, 0)):
    b = fit(c1 * xu2, c1 * xd2); rows.append(dict(xu2=xu2, xd2=xd2, chi2=b[0], angles_deg=np.degrees(b[1]).tolist(), values=b[2])); print(f"x_u^2={xu2}, x_d^2={xd2}: chi2 {b[0]:.1f}  Vus Vcb Vub Vtd sind", np.round(b[2], 4).tolist() if b[2] else None, "angles", np.round(np.degrees(b[1]), 1).tolist(), flush=True)
out["scan"] = rows; json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12991_loops.json"), "w"), indent=1, default=float)
