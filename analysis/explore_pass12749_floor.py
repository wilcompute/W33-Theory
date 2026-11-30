"""Pass 12749 (3): denser y' floor Monte Carlo at one top-partner mass (run once per mass, in parallel).
usage: py -3 analysis/explore_pass12749_floor.py <M_VL_GeV> <nsamples>"""
import json, math, os, sys
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12747_round.py"), encoding="utf-8").read().split("rows = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12747_round.py")}
exec(src, G)
lam_end = G["lam_end"]
mvl, ns = float(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(int(mvl))
fl = []
for _ in range(ns):
    Mt = 172.80 + 0.26 * rng.normal(); a3 = 0.1180 + 0.0009 * rng.normal(); zf = 1 + 0.1 * rng.uniform(-1, 1)
    ys = []
    for lg in (11, 12, 13):
        try:
            ys.append(brentq(lambda p: lam_end(p, 10 ** lg, Mt, a3, zf, mvl), 0.05, 1.0, xtol=1e-4))
        except ValueError:
            pass
    if ys:
        fl.append(min(ys))
json.dump(dict(M_VL_GeV=mvl, samples=fl), open(os.path.join(ROOT, "data", f"explore_pass12749_floor_{int(mvl)}.json"), "w"))
print(f"M {mvl}: n {len(fl)} median {np.median(fl):.4f}")
