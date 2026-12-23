"""Pass 13110, item 4: can the point formula fix the steps?  coupling_a ~ 1/f(p_a) with f any C5-invariant quintic.  If (f(p_1), f(p_2), f(p_3)) has rank 3 on the space of invariant quintics, every ratio is attainable at fixed bundle map: the steps are moduli, not predictions."""
import itertools as it, json, os
import numpy as np, toe_pass13108_points as Z
HERE = os.path.dirname(os.path.abspath(__file__)); O = json.load(open(os.path.join(HERE, "..", "data", "toe_pass13108_scan.json")))
E = [e for e in it.product(range(6), repeat=5) if sum(e) == 5 and sum(i * k for i, k in enumerate(e)) % 5 == 0]; out = []
for o in O[:8]:
    P = Z.orbits(np.array(o["coef"])); M = np.array([[np.prod(x ** np.array(e)) for e in E] for _, x in P]); s = np.linalg.svd(M, compute_uv=False); t = np.exp(2 * np.pi * np.arange(3)); c = np.linalg.pinv(M) @ t; out.append(dict(k=o["k"], invariants=len(E), singular=s.tolist(), residual=float(abs(M @ c - t).max() / t.max()))); print(out[-1])
json.dump(out, open(os.path.join(HERE, "..", "data", "toe_pass13110_points.json"), "w"), indent=1)
