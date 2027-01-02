"""Pass 13204 M: how light does the lightest heavy five become along the knobs?  smallest nonzero singular value of the closedness table in each clock charge (0 doublets, 1 coloured partners, 2 removed by folding), relative to the same number at knob 1.  median over dice."""
import json
import numpy as np
import toe_pass13204_size as Z
from toe_pass13204_charm import FIX, OPT
from toe_pass13204_follow import mass
o = []
for name, f in (("charm knob", lambda k: (1 / k, 1, 1 / k)), ("pair knob", lambda k: (1, 1 / k, 1)), ("all", lambda k: (1 / k,) * 3)):
    for k in (1, 3, 10, 30, 100):
        v, n = [], set()
        for sd in range(8):
            r = np.random.default_rng(sd); F = {m: r.normal() * a for m, a in zip(FIX + OPT, f(k) + (1,) * 4)}; s = Z.M(F, r); y = [mass(s, c) for c in range(3)]; v.append([a[0][-1] for a in y]); n.add(tuple(a[1] for a in y))
        q = np.median(v, 0); o.append(dict(knob=name, k=k, low=q.tolist(), counts=[list(map(int, x)) for x in n])); print(name, k, ["%.1e" % x for x in q], n, flush=True)
json.dump(o, open("../data/toe_pass13204_light.json", "w"), indent=1)
