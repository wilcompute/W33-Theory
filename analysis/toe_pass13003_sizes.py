"""Pass 13003, part 5.  Statistics of the sizes.  (a) are the four sectors draws from one log-normal width? (b) are all 8 log ratios multiples of one unit (c ~ q^integer)?  Score = sum sin^2(pi x/k) over a scan of units; control: random ratios of the same magnitude.  (c) is the order 1 > 2 > 3 common?"""
import json, math, os
import numpy as np
from scipy.stats import bartlett
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}; rg = np.random.default_rng(3)
for i in (3, 12):
    z = np.array(json.load(open(os.path.join(ROOT, "data", f"toe_pass13001_threshold_{i}_0.6.json")))["split_c1_flux"]["x"]); S = dict(u=z[3:6], d=z[6:9], e=z[11:14], n=np.array([0, z[9], z[10]])); sd = {k: float(np.std(v, ddof=1)) for k, v in S.items()}; p = float(bartlett(*S.values()).pvalue); r = np.concatenate([[v[0] - v[2], v[1] - v[2]] for v in S.values()]); K = np.linspace(.35, 4, 1500)
    f = lambda r: np.mean(np.sin(math.pi * r[None] / K[:, None]) ** 2, 1); s = f(r); C = np.array([f(r * np.exp(rg.normal(size=8) * .35)).min() for _ in range(3000)]); Kb = K[s.argmin()]; out[i] = dict(widths=sd, bartlett_p=p, ratios=r.tolist(), unit=float(Kb), score=float(s.min()), p_unit=float(np.mean(C <= s.min())), integers=np.round(r / Kb, 2).tolist()); print(i, {k: round(v, 2) for k, v in sd.items()}, "one width? p =", round(p, 2), "| best unit", round(Kb, 3), "multiples", out[i]["integers"], "chance", out[i]["p_unit"])
    m = np.array([4.0, .9, 2.4, 1.]) ; w = np.array([sd[k] for k in "uden"]); out[i]["width_ratio_to_nu"] = (w / w[3]).tolist()
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13003_sizes.json"), "w"), indent=1)
