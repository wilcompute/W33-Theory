r"""Pass 12816b -- validated Z6-II engine on the SO(10)-type shift V = (1/3,1/2,1/2,0^5)(1/3,0^7) (modular: 6(V^2-v^2)=2).
Reports the gauge group, and per sector the net number of SO(10) 16-plets (weights whose projection onto the SO(10) span has
norm 5/4 = spinor), and the sector norms available to e^c-type singlets.  In a 16, hypercharge is the SO(10) one: k_Y = 5/3."""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import explore_pass12816_zn_engine as e
from explore_pass12813_z3orbifold import components
def fix6(i, g):
    if i == 0: return {1: 1, 2: 3, 3: 4, 4: 3, 5: 1}[g]
    if i == 1: return 3
    return 4
z6 = e.Orbifold([1 / 6, 1 / 3, -1 / 2], 6, fix6)
V = np.zeros(16); V[:3] = [1 / 3, 1 / 2, 1 / 2]; V[8] = 1 / 3
mod = 6 * (V @ V - z6.v @ z6.v)
g = z6.gauge(V); comps = components(g)
so10 = [c for c in comps if len(c) == 40]
res = dict(modular_6_V2_minus_v2=float(mod), gauge_components=sorted(len(c) for c in comps))
if so10:
    Q = np.linalg.svd(so10[0], full_matrices=False)[2][:5].T
    per = {}; ref = None
    for k in range(6):
        n = 0
        for P, r, D in z6.sector(V, k):
            pr = Q @ (Q.T @ P)
            if abs(pr @ pr - 5 / 4) > 1e-6: continue
            if ref is None: ref = pr
            # 16 vs 16b by the spinor class: pr.ref in Z/2 + {0} for same class
            same = abs(((pr @ ref) * 2) % 2) < 1e-6 or abs(((pr @ ref) * 2) % 2 - 2) < 1e-6
            n += D if same else -D
        per[k] = n / 16
    res["net16_per_sector"] = per; res["net16"] = sum(per.values())
print(json.dumps(res, indent=1, default=float))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12816_z6_so10.json"), "w"), indent=1, default=float)
