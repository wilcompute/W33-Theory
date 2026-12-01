"""Pass 12752 (5): extended to 30 TeV -- smooth falsifier curve y'_floor(M_VL) = a + b ln(M/TeV) for the median and 2.5/97.5 percentiles (80 MC samples per mass).
usage: py -3 analysis/explore_pass12752_floorfit.py"""
import json, math, os
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rows = []
for m in (1740, 3000, 4500, 6500, 10000, 20000, 30000):
    s = np.array(json.load(open(os.path.join(ROOT, "data", f"explore_pass12749_floor_{m}.json")))["samples"])
    rows.append(dict(M_TeV=m / 1e3, n=len(s), median=float(np.median(s)), p2_5=float(np.percentile(s, 2.5)), p97_5=float(np.percentile(s, 97.5)),
                     median_err=float(1.2533 * s.std() / math.sqrt(len(s)))))
x = np.log([r["M_TeV"] for r in rows])
fits = {k: np.polyfit(x, [r[k] for r in rows], 1).tolist() for k in ("median", "p2_5", "p97_5")}
cross = {k: math.exp((0.35 - v[1]) / v[0]) for k, v in fits.items()}
out = dict(rows=rows, fits_a_plus_b_lnM=dict((k, dict(b=v[0], a=v[1])) for k, v in fits.items()), M_TeV_where_floor_equals_0p35=cross,
           verdict="falsifier curve: median y'_floor = a + b ln(M/TeV); a measured partner at mass M with y' below the 2.5% curve excludes all "
                   "mu0-critical completions; the median crosses 0.35 near the mass given")
for r in rows:
    print(f"M {r['M_TeV']:.2f} TeV: median {r['median']:.4f} +- {r['median_err']:.4f}, 95% {r['p2_5']:.3f}-{r['p97_5']:.3f}")
for k, v in fits.items():
    print(f"fit {k}: y' = {v[1]:.4f} {v[0]:+.4f} ln(M/TeV); equals 0.35 at M = {cross[k]:.1f} TeV")
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12752_floorfit.json"), "w"), indent=1)
q = np.polyfit(x, [r["median"] for r in rows], 2)
out["quadratic_median"] = q.tolist()
print(f"quadratic median fit: y' = {q[2]:.4f} {q[1]:+.4f} L {q[0]:+.4f} L^2 (L = ln M/TeV)")
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12752_floorfit.json"), "w"), indent=1)
