"""Pass 13158e: can the slope of the sky (3.2 per cent per factor e in size) come from ageing: memories of ended pairs which wait for an heir?
Reads the grown small worlds.  share = waiting memories / waves.  If waiting memories are extra noise, the noise per wave is 1 + share, and the slope is d ln(1 + share) / d ln(size); waves grow like size^3."""
import glob
import json

import numpy as np

need = -0.0318  # n_s - 1, arXiv 2512.10613
rows = []
for name in sorted(glob.glob("../data/toe_pass13158_small_5_*.json")):
    for r in json.load(open(name))["rows"]:
        if r["births"]:
            rows.append([r["waves"], r["waiting"], r["ended"], r["births"]])
a = np.array(rows, float)
n, w = a[:, 0], a[:, 1]
c = float(w.mean())  # number waiting does not grow with the world
fit = np.polyfit(np.log(n), w, 1)
out = dict(rows=len(a), waiting_mean=c, waiting_max=float(w.max()), growth_of_waiting_per_e_waves=float(fit[0]), waves=[float(n.min()), float(n.max())], needed=need)
# slope from a constant number of waiting memories: share = c / n, ln-derivative = -3 c / n
out["slope_now"] = float(-3 * c / n.max())
out["waves_where_slope_fits"] = float(3 * c / -need)
out["slope_after_3_more_e"] = float(-3 * c / (n.max() * np.exp(9)))
# a fixed ageing rate g per factor e and fixed births: share -> (1-exp(-(3+g) x)) const: slope dies like exp(-(3+g)x)
x = np.linspace(0, 7, 8)
for g in (0.0, 0.03, 1.0):
    s = 0.5 * np.exp(-(3 + g) * x)
    out[f"rate_{g}"] = (np.gradient(np.log1p(s), x)).tolist()
print(json.dumps(out, indent=1))
json.dump(out, open("../data/toe_pass13158_age.json", "w"), indent=1)
