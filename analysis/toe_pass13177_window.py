"""Pass 13177 D2: where does our law win?  V = -P_L + y (P_R + P_F)/2 ... with carriers' sea of weight g, and sizes of the heights.  state rank r (family-right entangled over r levels, left pure): purity 1/r.
 window for r=2:  2 (e2-e1) < (b+c)/g < 6 (e3-e2), e_r = sea energy.   then: full free minimisation inside and outside; with matter (13176 'own','locked' rule) inside."""
import json
import numpy as np
from scipy.optimize import minimize
import toe_pass13176_sea as S
import toe_pass13177_heights as H
def st(r): X = np.zeros((3, 3, 3), complex); X[range(r), 0, range(r)] = 1 / np.sqrt(r); return np.concatenate([X.real.ravel(), X.imag.ravel()])
out = dict(window=[], free=[], matter=[])
for R in (.1, .3, .6, 1., 2.): e = [S.value(st(r), H.mp, R, 0)[0] for r in (1, 2, 3)]; out["window"].append(dict(size=R, low=2 * (e[1] - e[0]), high=6 * (e[2] - e[1]))); print(out["window"][-1], flush=True)
W = next(x for x in out["window"] if x["size"] == .6); lo, hi = W["low"], W["high"]; g = 1.
def run(x, a, tex=None, y=0., n=10, split=.5):
    mp = S.maps(S.TEX[tex]) if tex else None; best = None; rr = np.random.default_rng(2); hits = 0
    def f(v):
        V, G = H.val(v, (a, x * split, x * (1 - split)), 0); e, d = S.value(v, mp or H.mp, .6, y); return V + e, G + d
    for _ in range(n):
        o = minimize(f, rr.normal(size=54), jac=True, method="L-BFGS-B", options=dict(maxiter=1500, ftol=1e-15, gtol=1e-9)); hits = hits + 1 if best is not None and abs(o.fun - best.fun) < 1e-8 else (1 if best is None or o.fun < best.fun else hits)
        if best is None or o.fun < best.fun: best = o
    X = (best.x[:27] + 1j * best.x[27:]).reshape(3, 3, 3); X /= np.linalg.norm(X); s = np.linalg.svd(S.car_np(X), compute_uv=False); return dict(x=x, a=a, rule=tex, y=y, split=split, left=int((s < 5e-3 * s[0]).sum()) + 8, purities=H.pur(X), hits=hits)
m = (lo + hi) / 2
for x in (.5 * lo, .9 * lo, lo + .1 * (hi - lo), m, hi - .1 * (hi - lo), 1.1 * hi, 2 * hi): out["free"].append(run(x, -1.)); print(out["free"][-1], flush=True)
for a in (-.3 * m, -.1 * m, 0., .5 * m): out["free"].append(run(m, a)); print(out["free"][-1], flush=True)
for sp in (0., 1.): out["free"].append(run(m, -1., split=sp)); print(out["free"][-1], flush=True)
out["free"].append(run(m / 2, m / 2, split=1.)); print("left-right alike:", out["free"][-1])
for t in ("own", "locked"):
    for y in (.1, .2, .4): out["matter"].append(run(m, -1., t, y)); print(out["matter"][-1], flush=True)
json.dump(out, open("../data/toe_pass13177_window.json", "w"), indent=1)
