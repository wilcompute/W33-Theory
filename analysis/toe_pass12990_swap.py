"""Pass 12990.  (1) three shared points, but the size ORDER of the down partners permuted relative to the up partners (gap in Pass 12989); (2) smallest non-universality of the couplings, x_q = 1 + sum_A s_A P_A, that repairs quark mixing."""
import io, contextlib, itertools, json, math, os
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = {"__file__": os.path.join(ROOT, "analysis", "x.py")}; exec(open(os.path.join(ROOT, "analysis", "toe_pass12989_triangle.py"), encoding="utf-8").read().split("sol = {}")[0], G)
W, sizes, Jc, sind, ru, rd, signs, rg = (G[k] for k in ("W", "sizes", "Jc", "sind", "ru", "rd", "signs", "rg")); obs = np.array([.225, .0435, .0039]); out = {}
def mix(wu, wd, su, sd):
    U = []
    for w, r, s in ((wu, ru, su), (wd, rd, sd)):
        m = sizes(w, r, s)
        if m is None: return None
        e, u = np.linalg.eigh((w * m) @ w.conj().T); U.append((e, u[:, np.argsort(-np.abs(e))]))
    return U[0][1].conj().T @ U[1][1]
lr = lambda V: np.log(np.maximum(np.abs([V[0, 1], V[1, 2], V[0, 2]]), 1e-9) / obs)
for p in itertools.permutations(range(3)):
    if p == (0, 1, 2): continue
    b = (9e9,)
    for su, sd in itertools.product(signs, signs):
        for _ in range(3):
            F = lambda x: (lambda V: np.full(3, 4.) if V is None else lr(V))(mix(W(x), W(x)[:, p], su, sd)); r = least_squares(F, [rg.uniform(.1, 3), rg.uniform(.1, 3), rg.uniform(0, math.pi)], max_nfev=30, diff_step=1e-5); c = float(np.abs(r.fun).max())
            if c < b[0]: V = mix(W(r.x), W(r.x)[:, p], su, sd); b = (c, np.abs(V)[[0, 1, 0, 2], [1, 2, 2, 0]].tolist() if V is not None else None, float(abs(sind(V))) if V is not None else None)
    out[f"order {p}"] = b; print("(1) down order", p, "worst log-miss", round(b[0], 3), "Vus Vcb Vub Vtd", np.round(b[1], 4).tolist() if b[1] else None, "sin d", b[2] and round(b[2], 2), flush=True)
def full(y, su, sd):
    w = W(y[:3]); o = []
    for s in (y[3:6], y[6:9]): X = np.eye(3) + sum(s[a] * np.outer(w[:, a], w[:, a].conj()) for a in range(3)); o.append(np.linalg.solve(X, w))
    return mix(o[0], o[1], su, sd)
best = None
for su, sd in itertools.product(signs, signs):
    for _ in range(3):
        def F(y):
            V = full(y, su, sd); return np.full(11, 4.) if V is None else np.r_[lr(V) * 25, (abs(sind(V)) - .91) * 8, (math.log(abs(V[2, 0]) / .0092)) * 5, y[3:] / .1]
        r = least_squares(F, np.r_[math.radians(37) + rg.normal() * .15, math.radians(93) + rg.normal() * .3, rg.uniform(0, 1.5), rg.normal(size=6) * .05], max_nfev=40, diff_step=1e-5)
        if best is None or r.cost < best[0]: V = full(r.x, su, sd); best = (float(r.cost), r.x.tolist(), V)
V = best[2]; out["nonuniversal"] = dict(cost=best[0], largest_correction=float(np.abs(best[1][3:]).max()), corrections=best[1][3:], Vus_Vcb_Vub_Vtd=np.abs(V)[[0, 1, 0, 2], [1, 2, 2, 0]].tolist(), sin_delta=float(abs(sind(V)))); print("(2)", {k: np.round(v, 4).tolist() for k, v in out["nonuniversal"].items()})
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12990_swap.json"), "w"), indent=1, default=float)
