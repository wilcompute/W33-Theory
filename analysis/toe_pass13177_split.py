"""Pass 13177 D3: an energy that treats LEFT AND RIGHT ALIKE and still ends at our law.
 V = -al (P_L + P_R) + tr rF^3 - x tr rF^2      (rF = family part of the three-level-system state of the heights; sixth order in the heights).
 levels shared equally by r families: tr r^3 - x tr r^2 = 1/r^2 - x/r  ->  r=2 lowest for 5/6 < x < 3/2.  Then -P_L-P_R wants one side pure: left or right, chosen by itself.
 all 54 numbers free.  counts: law left, which side stays pure.   sea: carriers' sea added with weight 1 (size .6).   last: gravity's sign for lists of particles."""
import json
from collections import Counter
import numpy as np
from scipy.optimize import minimize
import toe_pass13176_sea as S
import toe_pass13177_heights as H
def f(v, al, x, g):
    V, G = H.val(v, (-al, -al, -x), g); X = (v[:27] + 1j * v[27:]).reshape(3, 3, 3); n = np.linalg.norm(X); X = X / n; r = np.einsum("pab,qab->pq", X, X.conj()); V += np.trace(r @ r @ r).real; D = 6 * np.einsum("pq,qab->pab", r @ r, X); D = (D - X * np.vdot(X, D).real) / n; return V, G + np.concatenate([D.real.ravel(), D.imag.ravel()])
def run(al, x, g, n=16):
    q = np.random.default_rng(4); L = []
    for _ in range(n):
        o = minimize(f, q.normal(size=54), args=(al, x, g), jac=True, method="L-BFGS-B", options=dict(maxiter=2000, ftol=1e-15, gtol=1e-9)); X = (o.x[:27] + 1j * o.x[27:]).reshape(3, 3, 3); X /= np.linalg.norm(X); s = np.linalg.svd(S.car_np(X), compute_uv=False); L.append((o.fun, int((s < 5e-3 * s[0]).sum()) + 8, H.pur(X)))
    e = min(z[0] for z in L); B = [z for z in L if z[0] < e + 1e-6]; return dict(al=al, x=x, sea=g, left=sorted({z[1] for z in B}), lowest_hits=len(B), side=dict(Counter("left pure" if z[2][0] > .99 and z[2][1] < .99 else "right pure" if z[2][1] > .99 and z[2][0] < .99 else "both" if z[2][0] > .99 else "none" for z in B)), purities=B[0][2])
out = dict(runs=[])
for al in (.05, .3, 1.): out["runs"] += [run(al, x, 0.) for x in (.6, .8, .9, 1.1, 1.3, 1.45, 1.6)]
out["runs"] += [run(.3, x, 1.) for x in (.9, 1.1, 1.3)] + [run(-.1, 1.1, 0.)]
for o in out["runs"]: print(o)
N = lambda scal, weyl, vec: scal + weyl - 4 * vec
out["gravity"] = {"E6 with partners, n families: 3(27n-78)": [3 * (27 * n - 78) for n in range(1, 6)], "E6 no partners, 3 families, heights 3x27": N(162, 81, 78), "SU(3)^3 no partners, heights 3x27": N(162, 81, 24), "SU(3)^3 no partners, heights 3x9": N(54, 81, 24), "standard model, 3 neutrinos": N(4, 48, 12), "SU(5) with partners n fam + 24 + 5 + 5": [3 * (15 * n + 34 - 24) for n in range(1, 4)]}
n = out["gravity"]["E6 with partners, n families: 3(27n-78)"][2]; out["gravity"]["cutoff / reduced Planck mass for 9"] = float(np.sqrt(96 * np.pi ** 2 / n)); print(out["gravity"])
json.dump(out, open("../data/toe_pass13177_split.json", "w"), indent=1)
