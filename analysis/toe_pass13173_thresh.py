"""Pass 13173 C2: how much weight may the carriers have before the second split changes?  three copies, size 1."""
import json
import numpy as np
from scipy.optimize import minimize
from toe_pass13173_second import en, nrm, kind
r = np.random.default_rng(1); out = []
for g in (.02, .05, .1, .2, .3, .5, 1, 2, 4):
    b = min((minimize(lambda z: 1e3 * en(nrm(z), 1., 3, g), r.normal(size=9), method="Powell", options=dict(maxiter=50)) for _ in range(12)), key=lambda q: q.fun); out.append(dict(carriers=g, kinds=sorted(kind(v) for v in nrm(b.x)), energy=float(b.fun))); print(out[-1])
json.dump(out, open("../data/toe_pass13173_thresh.json", "w"), indent=1)
