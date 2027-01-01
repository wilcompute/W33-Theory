"""Pass 13178 C: one rule behind the energy of the heights?  Rule: as few separate records as possible (pure parts are cheap), but the height must SURVIVE THE LOSS of any one family: no family mixture may hold more than half, rF <= 1/2.
 V = -al (P_L + P_R) - be P_F (fourth order, left and right alike) + big * sum max(0, p_i - cap)^2.   all 54 numbers free.  cap 1/2 = one family may be lost; cap 1 = none; cap 1/3 = spread over all."""
import json
from collections import Counter
import numpy as np
from scipy.optimize import minimize
import toe_pass13176_sea as S
import toe_pass13177_heights as H
def f(v, al, be, cap, big=40.):
    V, G = H.val(v, (-al, -al, -be), 0); X = (v[:27] + 1j * v[27:]).reshape(3, 3, 3); n = np.linalg.norm(X); X = X / n; r = np.einsum("pab,qab->pq", X, X.conj()); p, U = np.linalg.eigh(r); x = np.maximum(p - cap, 0); V += big * (x ** 2).sum(); D = 4 * big * np.einsum("pq,qab->pab", (U * x) @ U.conj().T, X); D = (D - X * np.vdot(X, D).real) / n; return V, G + np.concatenate([D.real.ravel(), D.imag.ravel()])
out = []
for cap in (1., .5, 1 / 3):
    for al, be in ((1, 1), (1, .1), (.1, 1), (1, 0), (0, 1), (.3, .3)):
        q = np.random.default_rng(1); L = []
        for _ in range(16):
            o = minimize(f, q.normal(size=54), args=(al, be, cap), jac=True, method="L-BFGS-B", options=dict(maxiter=3000, ftol=1e-15, gtol=1e-9)); X = (o.x[:27] + 1j * o.x[27:]).reshape(3, 3, 3); X /= np.linalg.norm(X); s = np.linalg.svd(S.car_np(X), compute_uv=False); L.append((o.fun, int((s < 2e-2 * s[0]).sum()) + 8, H.pur(X)))
        e = min(z[0] for z in L); B = [z for z in L if z[0] < e + 1e-5]; out.append(dict(cap=cap, al=al, be=be, left=sorted({z[1] for z in B}), hits=len(B), purities=B[0][2], side=dict(Counter("L" if z[2][0] > z[2][1] + .1 else "R" if z[2][1] > z[2][0] + .1 else "-" for z in B)))); print(out[-1], flush=True)
json.dump(out, open("../data/toe_pass13178_keep.json", "w"), indent=1)
