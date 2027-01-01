"""Pass 13192 D: is gravity under control on the small circle?  three honest measures for the worlds that work in 13191.
 (1) loop scale of gravity: L^3 = 24 pi^3 M5^3 / n, n = number of kinds in the loop; (2) energy of the circle against its curvature: n_net x .079 / (M5 2 pi R)^3; (3) loop scale of the force: 24 pi^3 / (g^2 2 pi R C)."""
import json
import numpy as np
R = [r for r in json.load(open("../data/toe_pass13191_full.json"))["rows"] if r["rule"] == "free" and r["m0"] == .3 and r["miss"] < .5 and .025 < r["neutrino"] < .1]; MP = 2.435e18; o = []
from scipy.special import zeta
cas = 3 * zeta(5) / (4 * np.pi ** 2)                                     # five dimensional free energy per state: 3 zeta(5) / (4 pi^2 L^5)
for M in sorted({r["M"] for r in R}):
    iR = M / .207; M5 = (MP ** 2 * iR / 2 / np.pi) ** (1 / 3); g2 = 4 * np.pi / 36; o.append(dict(M=M, circle_over_gravity=iR / M5, loops_one_kind=float(M5 * (24 * np.pi ** 3) ** (1 / 3) / iR), loops_E8_kinds=float(M5 * (24 * np.pi ** 3 / (248 * 16)) ** (1 / 3) / iR), backreaction_net5=float(5 * 248 * cas / (2 * np.pi * M5 / iR) ** 3), force_loops_E6=float(24 * np.pi ** 3 / (g2 * 2 * np.pi * 12)), force_loops_E8=float(24 * np.pi ** 3 / (g2 * 2 * np.pi * 30)))); print({k: float("%.3g" % v) for k, v in o[-1].items()})
json.dump(o, open("../data/toe_pass13192_gravity.json", "w"), indent=1)
