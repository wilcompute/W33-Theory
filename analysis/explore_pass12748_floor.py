"""Pass 12748 (4): y' floor band vs top-partner mass.  Monte Carlo over M_t = 172.80 +- 0.26 GeV, alpha_s = 0.1180 +- 0.0009, threshold
Z-term 1 +- 10%; floor = min y' zeroing lambda at 1e11, 1e12 or 1e13 GeV.  M_VL = 1.74, 2.5, 4, 6, 8 TeV.
usage: py -3 analysis/explore_pass12748_floor.py"""
import json, math, os
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12747_round.py"), encoding="utf-8").read().split("rows = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12747_round.py")}
exec(src, G)
lam_end = G["lam_end"]
rng = np.random.default_rng(12748)
out = []
for mvl in (1740.0, 2500.0, 4000.0, 6000.0, 8000.0):
    fl = []
    for _ in range(24):
        Mt = 172.80 + 0.26 * rng.normal(); a3 = 0.1180 + 0.0009 * rng.normal(); zf = 1 + 0.1 * rng.uniform(-1, 1)
        ys = []
        for lg in (11, 12, 13):
            try:
                ys.append(brentq(lambda p: lam_end(p, 10 ** lg, Mt, a3, zf, mvl), 0.05, 1.0, xtol=1e-4))
            except ValueError:
                pass
        if ys:
            fl.append(min(ys))
    fl = np.array(fl)
    out.append(dict(M_VL_GeV=mvl, median=float(np.median(fl)), p2_5=float(np.percentile(fl, 2.5)), p97_5=float(np.percentile(fl, 97.5)), n=len(fl)))
    print(f"M_VL {mvl/1e3:.2f} TeV: floor median {np.median(fl):.3f}, 95% {np.percentile(fl, 2.5):.3f}-{np.percentile(fl, 97.5):.3f} (n = {len(fl)})", flush=True)
json.dump(dict(rows=out), open(os.path.join(ROOT, "data", "explore_pass12748_floor.json"), "w"), indent=1)
