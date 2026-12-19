"""Pass 13003, part 4.  One complex family octet Phi plus one triplet chi, random CP-conserving renormalisable potentials: are all three zeros of Phi tilted, is CP broken, do the overlaps look like the data (.90, .98, .89)?   usage: script.py seed n"""
import json, os, sys
import numpy as np
from scipy.optimize import minimize
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); seed, N = int(sys.argv[1]), int(sys.argv[2]); rg = np.random.default_rng(seed); T = np.trace
def mat(p): q = (p[:9] + 1j * p[9:18]).reshape(3, 3); return q - np.eye(3) * T(q) / 3
def V(p, k):
    P = mat(p); c = p[18:21] + 1j * p[21:24]; H = P.conj().T; Q = P @ P; n = T(H @ P).real; s = T(Q); x = np.vdot(c, c).real; Pc = P @ c; Hc = H @ c
    return -n + k[0] * s.real + k[1] * T(Q @ P).real + k[2] * T(H @ Q).real + k[3] * n * n + k[4] * abs(s) ** 2 + k[5] * T(H @ P @ H @ P).real + k[6] * T(H @ H @ Q).real + k[7] * s.real * n + k[8] * (s * s).real - k[9] * x + k[10] * x * x + k[11] * np.vdot(c, Pc).real + k[12] * np.vdot(Pc, Pc).real + k[13] * np.vdot(Hc, Hc).real + k[14] * np.vdot(Hc, Pc).real + k[15] * x * n + k[16] * x * s.real
R = []; un = 0
for _ in range(N):
    k = np.r_[rg.uniform(-1, 1, 3), rg.uniform(.5, 2), rg.uniform(-1, 1, 5), rg.uniform(.2, 1.5), rg.uniform(.5, 2), rg.uniform(-1.5, 1.5, 4), rg.uniform(-.5, .5, 2)]; best = None
    for _ in range(4):
        r = minimize(V, rg.normal(size=24) * .6, args=(k,), method="BFGS", options=dict(maxiter=250)); best = r if best is None or r.fun < best.fun else best
    if not np.isfinite(best.fun) or best.fun < -1e3: un += 1; continue
    P = mat(best.x); P = P / np.linalg.norm(P); e, W = np.linalg.eig(P); G = W.conj().T @ W; o = sorted([abs(G[0, 1]), abs(G[1, 2]), abs(G[0, 2])]); tr = G[0, 1] * G[1, 2] * G[2, 0]; gap = min(abs(e[0] - e[1]), abs(e[1] - e[2]), abs(e[0] - e[2])); R.append([*map(float, o), float(abs(np.angle(tr))) if abs(tr) > 1e-5 else 0., float(gap), float(np.linalg.norm(best.x[18:]))])
json.dump(dict(unbounded=un, rows=R), open(os.path.join(ROOT, "data", f"toe_pass13003_tilt_{seed}.json"), "w"))
