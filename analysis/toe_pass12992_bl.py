"""Pass 12992.  (1) local coupling proportional to the B-L charge of the partner (SO(10) adjoint vev): U +4/3, D -2/3, E -2 -> s_u : s_d : s_e = 1 : -1/2 : -3/2; compared with other ratios.
 (2) leptons on the SAME triangle: charged leptons have no free parameter (signs only); neutrinos N = sum n_A v_A v_A^T with two or three points.  (3) spread of d_n.  (4) sizes."""
import itertools, json, math, os
import numpy as np
from scipy.optimize import least_squares
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = {"__file__": os.path.join(ROOT, "analysis", "x.py")}; exec(open(os.path.join(ROOT, "analysis", "toe_pass12991_isospin.py"), encoding="utf-8").read().split("for nm, t in")[0], S)
build, vals, signs, rg, T, W, sizes, ru, rd = (S[k] for k in ("build", "vals", "signs", "rg", "T", "W", "sizes", "ru", "rd")); ob0 = np.array([.225, .0435, .0039, .0092, .91]); out = {}
def resid(y, t, su, sd, ob=ob0):
    b = build(y, t, su, sd)
    if b is None: return np.full(5, 200.)
    v = vals(b[0]); return np.r_[np.log(np.maximum(v[:4], 1e-9) / ob[:4]) / [.01, .03, .05, .05], (v[4] - ob[4]) / .05]
def best(t, n=3):
    b = (9e9,)
    for su, sd in itertools.product(signs, signs):
        for _ in range(n):
            r = least_squares(resid, [math.radians(35) + rg.normal() * .1, math.radians(97) + rg.normal() * .25, rg.uniform(.1, 1), rg.choice([-1, 1]) * .025], args=(t, su, sd), max_nfev=25, diff_step=1e-5)
            if 2 * r.cost < b[0]: b = (float(2 * r.cost), r.x, su, sd)
    return b
def edm(y, t, su, sd, mu=.76, md=79.): V, o = build(y, t, su, sd); a, b = o[0][2], o[1][2]; return 1.5e-16 * abs(float(T["theta"](o[0][1][None], o[1][1][None], (a * mu / np.abs(a).min())[None], (b * md / np.abs(b).min())[None], gauge=.3)[0]))
fits = {}
for nm, t in (("B-L: 1 : -1/2", (1, -.5)), ("isospin 1 : -1", (1, -1)), ("1 : -2", (1, -2))): b = best(t); fits[nm] = (b, t); out[nm] = dict(chi2=b[0], angles=np.degrees(b[1][:3]).tolist(), s_u=float(b[1][3]), values=vals(build(b[1], t, b[2], b[3])[0]), dn=edm(b[1], t, b[2], b[3])); print("(1)", nm, {k: np.round(v, 4).tolist() if k != "dn" else f"{v:.1e}" for k, v in out[nm].items()}, flush=True)
# (2)
re = np.array([1 / (16.8 * 207), 1 / 16.8, 1.]); tgt = np.array([.309, .0222, .48, .0298]); err = np.array([.009, .0007, .04, .001])
def pmns(Ue, N):
    R, m, _ = np.linalg.svd(N); R = R[:, ::-1]; m = m[::-1]; u = np.abs(Ue.conj().T @ R) ** 2; e3 = u[0, 2]; return np.array([u[0, 1] / (1 - e3), e3, u[1, 2] / (1 - e3), (m[1] ** 2 - m[0] ** 2) / (m[2] ** 2 - m[0] ** 2)]), m
for nm, ((c, y, su, sd), t) in list(fits.items())[:2]:
    w = W(y[:3]); se = y[3] * (-1.5 if nm[0] == "B" else -1.); X = np.eye(3) + se * np.outer(w[:, 2], w[:, 2].conj()); wp = np.linalg.solve(X, w)
    for label, keep in (("points 1,2", (0, 1)), ("points 1,3", (0, 2)), ("points 2,3", (1, 2)), ("all three", (0, 1, 2))):
        B = (9e9,)
        for s in signs:
            m = sizes(wp, re, s)
            if m is None: continue
            e, u = np.linalg.eigh((wp * m) @ wp.conj().T); Ue = u[:, np.argsort(-np.abs(e))]
            for conj in (0, 1):
                z = w.conj() if conj else w
                def F(p): n = np.zeros(3, complex); n[keep[0]] = 1; n[keep[1]] = np.exp(p[0] + 1j * p[1]); n[keep[-1]] += np.exp(p[2] + 1j * p[3]) if len(keep) == 3 else 0; return (pmns(Ue, (z * n) @ z.T)[0] - tgt) / err
                for _ in range(8):
                    r = least_squares(F, np.r_[rg.normal() * 1.5, rg.uniform(0, 6.3), rg.normal() * 1.5, rg.uniform(0, 6.3)], max_nfev=60)
                    if 2 * r.cost < B[0]: B = (float(2 * r.cost), (F(r.x) * err + tgt).tolist(), int(conj))
        out[f"leptons {nm}, {label}"] = dict(chi2=B[0], s12_s13_s23_r=B[1]); print("(2)", nm, label, "chi2", round(B[0], 1), "s12^2 s13^2 s23^2 ratio", np.round(B[1], 4).tolist(), flush=True)
# (3)
nm = min(list(fits)[:2], key=lambda k: fits[k][0][0]); (c, y, su, sd), t = fits[nm]; d = []
for _ in range(24):
    r = least_squares(resid, y, args=(t, su, sd, ob0 * np.exp(rg.normal(size=5) * [.005, .02, .05, .03, .03])), max_nfev=12, diff_step=1e-5); d.append(edm(r.x, t, su, sd, .76 * math.exp(rg.normal() * .2), 79 * math.exp(rg.uniform(-2, 0))))
out["dn_range"] = np.percentile(d, [5, 16, 50, 84, 95]).tolist(); print("(3)", nm, "d_n 5-95%:", ["%.1e" % x for x in out["dn_range"]])
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12992_bl.json"), "w"), indent=1, default=float)
