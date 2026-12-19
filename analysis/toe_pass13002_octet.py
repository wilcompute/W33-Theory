"""Pass 13002, part 4.  Can the general CP-conserving renormalisable potential of ONE complex family octet Phi have a vacuum whose three eigenvectors (= three points) are tilted and CP violating?
 V = -m Tr P+P + a Re Tr P^2 + b Re Tr P^3 + b' Re Tr P+P^2 + l1 (Tr P+P)^2 + l2 |Tr P^2|^2 + l3 Tr (P+P)^2 + l4 Tr P+P+PP + l5 Re (Tr P^2) Tr P+P + l6 Re (Tr P^2)^2.  Random real couplings, global minimum from several starts."""
import json, os
import numpy as np
from scipy.optimize import minimize
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); rg = np.random.default_rng(5); T = np.trace
def mat(p): q = (p[:9] + 1j * p[9:]).reshape(3, 3); return q - np.eye(3) * T(q) / 3
def V(p, k): P = mat(p); H = P.conj().T; Q = P @ P; n = T(H @ P).real; s = T(Q); return -n + k[0] * s.real + k[1] * T(Q @ P).real + k[2] * T(H @ Q).real + k[3] * n * n + k[4] * abs(s) ** 2 + k[5] * T(H @ P @ H @ P).real + k[6] * T(H @ H @ Q).real + k[7] * s.real * n + k[8] * (s * s).real
rows = []; un = 0
for _ in range(150):
    k = np.r_[rg.uniform(-1, 1), rg.uniform(-1, 1, 2), rg.uniform(.5, 2), rg.uniform(-1, 1, 5)]
    best = None
    for _ in range(4):
        r = minimize(V, rg.normal(size=18) * .6, args=(k,), method="BFGS", options=dict(maxiter=250))
        if best is None or r.fun < best.fun: best = r
    if best.fun < -1e3 or not np.isfinite(best.fun): un += 1; continue
    P = mat(best.x); P = P / np.linalg.norm(P); e, W = np.linalg.eig(P); nn = np.linalg.norm(P @ P.conj().T - P.conj().T @ P); gap = min(abs(e[0] - e[1]), abs(e[1] - e[2]), abs(e[0] - e[2])); G = W.conj().T @ W; o = sorted([abs(G[0, 1]), abs(G[1, 2]), abs(G[0, 2])]); tr = G[0, 1] * G[1, 2] * G[2, 0]; rows.append((nn, gap, *o, abs(np.angle(tr)) if abs(tr) > 1e-6 else 0., *np.abs(e.imag).tolist()))
R = np.array(rows); n = len(R); normal = R[:, 0] < 1e-3; deg = (R[:, 1] < 1e-3); tilt = ~normal & ~deg; three = tilt & (R[:, 2] > .05); cp = three & (np.minimum(R[:, 5], np.pi - R[:, 5]) > .02); like = three & (R[:, 2] > .8)
out = dict(n=n, unbounded=un, normal=int(normal.sum()), degenerate=int((deg & ~normal).sum()), tilted=int(tilt.sum()), all_three_tilted=int(three.sum()), cp_violating=int(cp.sum()), like_data=int(like.sum()), rows=R.tolist()); print({k: v for k, v in out.items() if k != "rows"}); print("examples all tilted (overlaps, phase deg):", [(np.round(r[2:5], 2).tolist(), round(float(np.degrees(r[5])), 1)) for r in R[three][:10]])
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13002_octet.json"), "w"), indent=1)
# sizes as common low-degree functions: c = a + b l needs (c1-c3)/(c2-c3) equal for all sectors; same for 1/c, ln|c|, and Mobius is free
for i in (12, 3):
    d = json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_0.6.json")))["split_c2_flux"]["x"]; import sys; sys.path.insert(0, os.path.join(ROOT, "analysis"))
    import toe_pass13001_threshold as H
    _, a = H.start(i); c = dict(u=a[0][0] * np.exp(d[3:6]), d=a[0][1] * np.exp(d[6:9]), e=a[1] * np.exp(d[11:14]), n=np.array([1, a[2][0] * np.exp(d[9]), a[2][1] * np.exp(d[10])]))
    for nm, g in (("c", lambda v: v), ("1/c", lambda v: 1 / v), ("ln|c|", lambda v: np.log(abs(v))), ("sqrt|c| sign", lambda v: np.sign(v) * abs(v) ** .5), ("1/sqrt|c| sign", lambda v: np.sign(v) * abs(v) ** -.5)): print(i, nm, "common ratio (f1-f3)/(f2-f3):", {s: round(float((g(v)[0] - g(v)[2]) / (g(v)[1] - g(v)[2])), 3) for s, v in c.items()})
