"""Pass 13026, part 4b.  Neutral partners at the three nonzero half periods (permuted by the 120-degree rotation; the points the factor-3
operator sums over) instead of the rotation fixed points.  Coupling C[a,c] = psi_a(p_c) for the three-flux families with (1/2,1/2);
universality for the strong-CP argument needs C C^+ proportional to 1.  Also the origin plus the three half periods (all of E[2])."""
import json, os, numpy as np
from toe_pass13026_cover import theta_modes
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); tau = np.exp(2j * np.pi / 3); O = {}
sets = {"three nonzero half periods": [(.5, 0), (0, .5), (.5, .5)], "rotation fixed points": [(0, 0), (1 / 3, 2 / 3), (2 / 3, 1 / 3)]}
for a1, at in ((.5, .5), (0, 0), (.5, 0), (0, .5)):
    for nm, P in sets.items():
        C = np.array([theta_modes(np.array(p), tau, a1, at, 3) for p in P]).T; G = C @ C.conj().T; G = G / np.trace(G).real * 3
        O[f"{nm} | ({a1},{at})"] = dict(rank=int(np.linalg.matrix_rank(C, 1e-9)), deviation=float(np.abs(G - np.eye(3)).max()), gram_abs=np.round(np.abs(G), 5).tolist())
        print(f"{nm:28s} ({a1},{at}): rank {O[f'{nm} | ({a1},{at})']['rank']}, |CC+ - 1| = {O[f'{nm} | ({a1},{at})']['deviation']:.2e}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13026_halfperiods.json"), "w"), indent=1)
