r"""Pass 12837c -- does the induced Weyl^2 term put a spin-2 ghost below the cutoff?
Induced beta_W(k) = (c/16 pi^2) ln(Lambda^2/k^2) multiplying W^2 (trace-anomaly normalisation <T> = (c W^2 - a E)/16 pi^2).
Stelle: S = int [Mbar^2 R/2 - W^2/(2 f^2)] has a spin-2 ghost at m2^2 = f^2 Mbar^2 / 2; with 1/(2 f^2) = beta_W,
m2^2 = Mbar^2/(4 beta_W).  A pole below the cutoff needs x = k/Lambda < 1 with (c/4 pi^2) x^2 ln(1/x^2) = (Mbar/Lambda)^2.
max_x x^2 ln(1/x^2) = 1/e, so a ghost below the cutoff requires c >= 4 pi^2 e (Mbar/Lambda)^2.
(Normalisation conventions can shift c_crit by O(1) factors.)
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
c_model = 405 / 24 + 64 / 8
res = dict(c_model=c_model)
for lab, ratio in (("link_scale_Mbar_a_12.8", 12.8), ("lattice_light_Mbar_a_3.7", 3.7)):
    ccrit = 4 * np.pi ** 2 * np.e * ratio ** 2
    res[lab] = dict(c_critical=float(ccrit), safety_factor=float(ccrit / c_model))
x = np.linspace(1e-4, 1, 100000); res["max_x2_ln_1_over_x2"] = float(np.max(x ** 2 * np.log(1 / x ** 2)))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12837_weyl_ghost.json"), "w"), indent=1)
