"""Pass 12750 (2): when do asymptotic safety (lambda(M_Pl) = 0) and mu0 criticality (floor) separate?  For a given partner mass and an
input-uncertainty scenario (today: sigma(M_t) = 0.26, sigma(alpha_s) = 0.0009, threshold +-10%; FCC-ee: 0.04, 0.0002, +-3%), sample both y'_floor
and y'_AS on the same draws; report their difference distribution and the y' measurement precision needed for a 3 sigma separation.
usage: py -3 analysis/explore_pass12750_asfloor.py <M_VL_GeV> <scenario: today|fcc> <n>"""
import json, math, os, sys
import numpy as np
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12747_round.py"), encoding="utf-8").read().split("rows = []")[0]
G = {"__file__": os.path.join(HERE, "explore_pass12747_round.py")}
exec(src, G)
lam_end = G["lam_end"]
mvl, scen, n = float(sys.argv[1]), sys.argv[2], int(sys.argv[3])
sMt, sas, sz = (0.26, 0.0009, 0.10) if scen == "today" else (0.04, 0.0002, 0.03)
rng = np.random.default_rng(int(mvl) + (0 if scen == "today" else 7))
rows = []
for _ in range(n):
    Mt = 172.80 + sMt * rng.normal(); a3 = 0.1180 + sas * rng.normal(); zf = 1 + sz * rng.uniform(-1, 1)
    ys = []
    for lg in (11, 12, 13):
        try:
            ys.append(brentq(lambda p: lam_end(p, 10 ** lg, Mt, a3, zf, mvl), 0.05, 1.0, xtol=1e-4))
        except ValueError:
            pass
    try:
        yas = brentq(lambda p: lam_end(p, 2.435e18, Mt, a3, zf, mvl), 0.05, 0.9, xtol=1e-4)
    except ValueError:
        yas = None
    if ys and yas:
        rows.append((min(ys), yas))
a = np.array(rows); diff = a[:, 1] - a[:, 0]
need = float(np.mean(diff) / 3)  # y' precision for 3 sigma, ignoring theory spread
spread = float(np.std(diff))
out = dict(M_VL_GeV=mvl, scenario=scen, n=len(a), floor_mean=float(a[:, 0].mean()), floor_std=float(a[:, 0].std()), AS_mean=float(a[:, 1].mean()),
           AS_std=float(a[:, 1].std()), diff_mean=float(diff.mean()), diff_std=spread,
           sigma_y_for_3sigma=float(math.sqrt(max(0.0, (diff.mean() / 3) ** 2 - spread ** 2))) if diff.mean() / 3 > spread else 0.0)
print(json.dumps(out))
json.dump(out, open(os.path.join(ROOT, "data", f"explore_pass12750_asfloor_{int(mvl)}_{scen}.json"), "w"), indent=1)
