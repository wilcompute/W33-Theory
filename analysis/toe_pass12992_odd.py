"""Pass 12992, part 2: B-L is odd under L <-> R, so x_L = 1 + s_q P_3 and x_R = 1 - s_q P_3 (s_u : s_d = 1 : -1/2).  Y = X_L M^-1 X_R: a product of hermitian matrices, det Y real (theta = 0 at tree level).  Refit."""
import itertools, json, math, os
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = {"__file__": os.path.join(ROOT, "analysis", "x.py")}; exec(open(os.path.join(ROOT, "analysis", "toe_pass12989_triangle.py"), encoding="utf-8").read().split("sol = {}")[0], G); W, sind, ru, rd, signs, rg = (G[k] for k in ("W", "sind", "ru", "rd", "signs", "rg")); ob = np.array([.225, .0435, .0039, .0092, .91]); out = {}
def left(w, r, sg, s, odd):
    P = np.outer(w[:, 2], w[:, 2].conj()); L, R = np.linalg.inv(np.eye(3) + s * P), np.linalg.inv(np.eye(3) + (-s if odd else s) * P); a, b = R @ w, L @ w; t = np.log(1 / r); x = t.copy(); f = lambda y: np.log(np.linalg.svd((a * (sg * np.exp(y))) @ b.conj().T, compute_uv=False)) - t
    for _ in range(40):
        F = f(x)
        if np.abs(F).max() < 1e-9: return np.linalg.svd((a * (sg * np.exp(x))) @ b.conj().T)[2].conj().T
        x = x - np.clip(np.linalg.solve(np.array([(f(x + 1e-5 * e) - F) / 1e-5 for e in np.eye(3)]).T, F), -1, 1)
    return None
def V_(y, t, su, sd, odd): A, B = left(W(y[:3]), ru, su, t[0] * y[3], odd), left(W(y[:3]), rd, sd, t[1] * y[3], odd); return None if A is None or B is None else A.conj().T @ B
v_ = lambda V: np.array([abs(V[0, 1]), abs(V[1, 2]), abs(V[0, 2]), abs(V[2, 0]), abs(sind(V))])
for nm, t, odd in (("control: even, 1 : -1/2", (1, -.5), False), ("B-L odd, 1 : -1/2", (1, -.5), True), ("odd, 1 : -1", (1, -1), True)):
    b = (1e6,)
    for su, sd in itertools.product(signs, signs):
        for _ in range(6):
            def F(y):
                try: V = V_(y, t, su, sd, odd)
                except np.linalg.LinAlgError: V = None
                if V is None: return np.full(5, 200.)
                v = v_(V); return np.r_[np.log(np.maximum(v[:4], 1e-9) / ob[:4]) / [.01, .03, .05, .05], (v[4] - ob[4]) / .05]
            r = least_squares(F, [math.radians(34.5) + rg.normal() * .02, math.radians(92) + rg.normal() * .12, math.radians(22.8) + rg.normal() * .12, (1 if _ % 2 == 0 else -1) * .025], max_nfev=40, diff_step=1e-5)
            if 2 * r.cost < b[0] and V_(r.x, t, su, sd, odd) is not None: b = (float(2 * r.cost), r.x, v_(V_(r.x, t, su, sd, odd)))
    out[nm] = dict(chi2=b[0], angles=np.degrees(b[1][:3]).tolist(), s_u=float(b[1][3]), values=b[2].tolist()); print(nm, {k: np.round(x, 4).tolist() for k, x in out[nm].items()}, flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12992_odd.json"), "w"), indent=1, default=float)
