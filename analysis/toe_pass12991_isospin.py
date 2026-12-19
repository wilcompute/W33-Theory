"""Pass 12991, part 2: ONE local coupling at the lightest-partner point: x_q = 1 + s_q |v_3><v_3|.  Variants: isospin (s_u = -s_d = s), common (s_u = s_d), up only, down only.  Three angles + s.  Neutron EDM of each solution from arXiv:2610.39697."""
import io, contextlib, itertools, json, math, os
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = {"__file__": os.path.join(ROOT, "analysis", "x.py")}; exec(open(os.path.join(ROOT, "analysis", "toe_pass12991_loops.py"), encoding="utf-8").read().split("rows = []")[0], G); W, sizes, vals, ru, rd, signs, rg = (G[k] for k in ("W", "sizes", "vals", "ru", "rd", "signs", "rg")); obs = np.array([.225, .0435, .0039]); out = {}
T = {"__file__": os.path.join(ROOT, "analysis", "x.py"), "__name__": "x"}; exec(open(os.path.join(ROOT, "analysis", "toe_pass12985_theta.py"), encoding="utf-8").read().split('if __name__ == "__main__"')[0], T)
def build(y, t, su, sd):
    w = W(y[:3]); P = np.outer(w[:, 2], w[:, 2].conj()); o = []
    for r, s, k in ((ru, su, t[0]), (rd, sd, t[1])):
        X = np.eye(3) + k * y[3] * P; wp = np.linalg.solve(X, w); m = sizes(wp, r, s)
        if m is None: return None
        e, u = np.linalg.eigh((wp * m) @ wp.conj().T); e2, u2 = np.linalg.eigh((w * m) @ w.conj().T); o.append((u[:, np.argsort(-np.abs(e))], X @ u2, e2))
    return o[0][0].conj().T @ o[1][0], o
for nm, t in (("isospin s_u = -s_d", (1, -1)), ("common s_u = s_d", (1, 1)), ("up only", (1, 0)), ("down only", (0, 1))):
    best = (9e9,)
    for su, sd in itertools.product(signs, signs):
        for k in range(4):
            def F(y):
                b = build(y, t, su, sd)
                if b is None: return np.full(5, 200.)
                v = vals(b[0]); return np.r_[np.log(np.maximum(v[:3], 1e-9) / obs) / [.01, .03, .05], math.log(v[3] / .0092) / .05, (v[4] - .91) / .05]
            r = least_squares(F, [math.radians(37) + rg.normal() * .2, math.radians(90) + rg.normal() * .4, rg.uniform(0, 3), rg.normal() * .06], max_nfev=30, diff_step=1e-5)
            if 2 * r.cost < best[0]: best = (float(2 * r.cost), r.x, su, sd)
    c, y, su, sd = best; V, o = build(y, t, su, sd); Mu, Md = o[0][2] * .76 / np.abs(o[0][2]).min(), o[1][2] * 79 / np.abs(o[1][2]).min(); th = float(T["theta"](o[0][1][None], o[1][1][None], Mu[None], Md[None], gauge=.3)[0])
    out[nm] = dict(chi2=c, angles_deg=np.degrees(y[:3]).tolist(), s=float(y[3]), values=vals(V), dn=1.5e-16 * abs(th)); print(nm, f"chi2 {c:.2f} s = {y[3]:+.4f} angles", np.round(np.degrees(y[:3]), 1).tolist(), "Vus Vcb Vub Vtd sind", np.round(vals(V), 4).tolist(), f"d_n = {1.5e-16 * abs(th):.1e}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12991_isospin.json"), "w"), indent=1, default=float)
