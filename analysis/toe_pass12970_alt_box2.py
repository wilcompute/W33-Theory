"""Pass 12970: extended search |p|,|q| <= 2 for the unique alternative Y with all SM charges, Y = (-2,-2,-2,1,1,4)/6
(exact normalisation sum (2Y)^2 = 10/3; block structure S(U(3)xU(2)xU(1))).  Massless-Y filter vectorised; spectrum as in
toe_pass12970_alt_hypercharge.py.  Also records the best 'distance to SM' (sum |n - n_SM|) to show how close it gets."""
import json, os, itertools
from fractions import Fraction as F
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "toe_pass12970_alt_hypercharge.py"), encoding="utf-8").read()
exec(src.split("box = [")[0])
Y = [F(x, 6) for x in (-2, -2, -2, 1, 1, 4)]; k = np.array([-2, -2, -2, 1, 1, 4])
vals = np.array(list(itertools.product(range(-2, 3), repeat=2)))  # 25
idx = np.array(list(itertools.product(range(25), repeat=5)))     # 9.8M x 5
P = vals[idx][:, :, 0]; Q = vals[idx][:, :, 1]
p6 = -P.sum(1); q6 = -Q.sum(1)
mass_p = (k[:5] * P).sum(1) + k[5] * p6; mass_q = (k[:5] * Q).sum(1) + k[5] * q6
keep = (mass_p == 0) & (mass_q == 0) & (np.abs(p6) <= 4) & (np.abs(q6) <= 4)
print("candidates after massless filter:", int(keep.sum()))
sols = []; best = (1e9, None)
for row in idx[keep]:
    W = [vals[r].astype(float) for r in row]; W.append(-sum(W, np.zeros(2)))
    if all(np.all(w == 0) for w in W): continue
    n = spectrum(Y, W)
    d = sum(abs(v - (3 if kk in SM else 0)) for kk, v in n.items()) + sum(3 for kk in SM if kk not in n)
    if d < best[0]: best = (d, dict(W=[w.tolist() for w in W], n={f"{a}|{b}": v for (a, b), v in n.items() if v}))
    if d < 1e-9: sols.append([w.tolist() for w in W])
out = dict(Y=[str(y) for y in Y], n_candidates=int(keep.sum()), n_SM_solutions=len(sols), examples=sols[:5],
           closest_distance=best[0], closest=best[1])
print("SM solutions:", len(sols), "closest distance:", best[0]); print(best[1])
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12970_alt_box2.json"), "w"), indent=1, default=str)
# --- near-SM count: all five SM reps exactly 3, every other chiral exotic 0, except (1,2,0) doublets (pseudo-real under SU(2)xU(1)_Y)
near = []
for row in idx[keep]:
    W = [vals[r].astype(float) for r in row]; W.append(-sum(W, np.zeros(2)))
    n = spectrum(Y, W)
    if all(abs(n.get(kk, 0) - 3) < 1e-9 for kk in SM) and all(abs(v) < 1e-9 for kk, v in n.items() if kk not in SM and kk != ("12", F(0))):
        near.append(dict(W=[w.tolist() for w in W], Y0_doublets=float(n.get(("12", F(0)), 0))))
# extra U(1)' (S(U(1)^6) directions trace-orthogonal to Y and to both flux vectors) for the first near-SM example
ex = None
if near:
    W = np.array(near[0]["W"]); M = np.vstack([np.ones(6), k.astype(float), W[:, 0], W[:, 1]])
    _, s_, vt = np.linalg.svd(M); null = vt[np.sum(s_ > 1e-9):]
    Y0trip = [S for S in itertools.combinations(range(6), 3) if sum(Y[i] for i in S) == 0]
    ex = dict(massless_extra_U1_count=int(null.shape[0]),
              Y0_triples=[list(S) for S in Y0trip],
              extra_U1_charges_of_Y0_triples=[[float(sum(v[i] for i in S)) for S in Y0trip] for v in null])
out2 = dict(n_near_SM=len(near), examples=near[:5], extra_U1_analysis=ex)
print("near-SM (exact 3 families, only Y=0 doublets left):", len(near)); print(ex)
json.dump(out2, open(os.path.join(ROOT, "data", "toe_pass12970_alt_near.json"), "w"), indent=1, default=str)
