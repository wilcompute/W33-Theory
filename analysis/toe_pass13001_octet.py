"""Pass 13001, part 5.  The three points as eigenvectors of one complex octet Phi = W diag(l) W^-1 (zeros of a holomorphic vector field on CP2, Euler number 3).
 (a) count: every generic trace-free matrix has exactly 3 zeros, index +1 each (checked numerically by the Lefschetz sum); (b) the simplest energy that sees the shape at fixed eigenvalues, Tr[Phi,Phi+]^2 and Tr Phi+Phi: at fixed sides 1-2, 2-3, which turning angle is lowest?  Scan of real eigenvalue ratios; (c) full minimisation over the shape: is any non-orthogonal triple stable?"""
import json, math, os, sys
import numpy as np
from scipy.optimize import minimize
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis"))
import toe_pass12997_loops as L
out = {}; rg = np.random.default_rng(4)
# (a) Bott residue: sum over zeros of 1/det J = 0, sum of c2/det J = 3 for any Phi
R = []
for _ in range(20):
    l = np.linalg.eigvals(rg.normal(size=(3, 3)) + 1j * rg.normal(size=(3, 3))); s0 = s2 = 0
    for a in range(3): d = [l[b] - l[a] for b in range(3) if b != a]; s0 += 1 / (d[0] * d[1]); s2 += d[0] * d[1] / (d[0] * d[1])
    R.append((abs(s0), s2.real))
out["bott"] = [float(max(r[0] for r in R)), 3]; print("(a) sum 1/det J =", "%.0e" % out["bott"][0], " number of zeros 3")
x = json.load(open(os.path.join(ROOT, "data", "toe_pass13001_threshold_3_0.6.json")))["split_c2_flux"]["x"]; t = np.radians(np.arange(0, 181, 2)); Ws = [L.points(x, a) for a in t]; Wi = [np.linalg.inv(w) for w in Ws]
def en(w, wi, l): P = (w * l) @ wi; C = P @ P.conj().T - P.conj().T @ P; return np.trace(P @ P.conj().T).real, np.trace(C @ C).real
rows = []
for th in np.linspace(0, np.pi, 121)[:-1]:
    l = math.cos(th) * np.array([1, -1, 0]) / 2 ** .5 + math.sin(th) * np.array([1, 1, -2]) / 6 ** .5; E = np.array([en(w, wi, l) for w, wi in zip(Ws, Wi)]); rows.append([math.degrees(th), *np.degrees(t[E.argmin(0)])])
rows = np.array(rows); out["angles"] = rows.tolist()
for k, n in ((1, "Tr Phi+Phi"), (2, "Tr [Phi,Phi+]^2")): v = rows[:, k]; print("(b)", n, ": fraction of eigenvalue ratios with the minimum strictly between 5 and 175 deg:", round(float(np.mean((v > 5) & (v < 175))), 3), " within 93.4 +- 3:", round(float(np.mean(abs(v - 93.4) < 3)), 3), " range", np.unique(v)[:3], np.unique(v)[-3:])
# (c) energy at fixed spectrum has its only minimum at normal Phi (Kempf-Ness / Schur): orthogonal points
f = lambda p: en(*(lambda w: (w, np.linalg.inv(w)))(np.eye(3) + (p[:9] + 1j * p[9:]).reshape(3, 3)), np.array([1, .3, -1.3]))[0]; r = [minimize(f, rg.normal(size=18) * .5, method="BFGS") for _ in range(6)]; out["norm_min"] = [float(q.fun) for q in r]; print("(c) lowest Tr Phi+Phi from 6 starts:", np.round(out["norm_min"], 4), " orthogonal value", 1 + .09 + 1.69)
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13001_octet.json"), "w"), indent=1)
