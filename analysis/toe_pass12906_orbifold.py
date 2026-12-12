"""Pass 12906 (Claude track): the orbifold doublet-triplet threshold (Passes 12729-12731: delta -> delta - (6/7) ln(Lambda R)/2 pi) applied to the
 kappa = 0 and the IR-focused vacua of toe_pass12906_kappa.py (data/toe_pass12906_kappa.json). Evidence: the hybrid's 0.004-0.006 before the
 unification factor (Pass 12744, W = 15 GeV) times F(sigma = 0.3).
usage: py -3 analysis/toe_pass12906_orbifold.py   (<1 s)"""
import json, math, os
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
k = json.load(open(os.path.join(ROOT, "data", "toe_pass12906_kappa.json"))); res = {}
for lab in ("scan_kappa0", "scan_focus"):
    d = np.array([o["zero_modes_light"] for o in k[lab]["rows"]]); dh = np.array([o["zero_modes_heavy"] for o in k[lab]["rows"]])
    res[lab] = {}
    for LR in (1, 10, 12, 14):
        sh = -(6 / 7) * math.log(LR) / (2 * math.pi)
        F = float(np.mean(np.exp(-(d + sh) ** 2 / 0.18)))
        res[lab][str(LR)] = dict(shift=sh, frac=[float(np.mean(np.abs(d + sh) < 0.5)), float(np.mean(np.abs(dh + sh) < 0.5))], F=F, evidence=[0.004 * F, 0.006 * F])
        print(f"{lab:12s} Lambda R = {LR:2d}: |delta| < 0.5 in {res[lab][str(LR)]['frac'][0]:.0%} / {res[lab][str(LR)]['frac'][1]:.0%}, F = {F:.3f}, "
              f"evidence {0.004 * F:.4f}-{0.006 * F:.4f}")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12906_orbifold.json"), "w"), indent=1)
print("wrote data/toe_pass12906_orbifold.json")
