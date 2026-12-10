r"""Pass 12832b -- (3) an A4-triplet potential whose minima pick one line (a flag); (2) what closes the G gap.
(3) Triplet basis: the four lines through p are tetrahedron vertices v_L in {(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)}/sqrt3.
    V(phi) = -|phi|^2 + |phi|^4/2 + c phi1 phi2 phi3 + l2 sum phi_i^4 (A4-invariant).  Minimise numerically over many
    starts; report the minimum direction's overlap with the line vertices and its stabiliser (Z3 if aligned with a line).
(2) Scalar-equivalents needed for Mbar*a = 12.8 with the lattice scalar B; compare light spectrum (3292) and a naive-
    fermion (16 doublers) upper estimate.
"""
import json, os
import numpy as np
from scipy.optimize import minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
V4 = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
def V(x, c, l2): r2 = x @ x; return -r2 + r2 ** 2 / 2 + c * x[0] * x[1] * x[2] + l2 * np.sum(x ** 4)
rng = np.random.default_rng(0); rows = []
for c in (-0.6, -0.2, 0.0, 0.2, 0.6):
    for l2 in (-0.1, 0.0, 0.1):
        best = None
        for _ in range(60):
            r = minimize(V, rng.normal(size=3), args=(c, l2), method="BFGS")
            if best is None or r.fun < best.fun: best = r
        u = best.x / np.linalg.norm(best.x)
        ov = V4 @ u
        rows.append(dict(c=c, l2=l2, direction=np.round(u, 4).tolist(), max_overlap_with_line=float(np.max(np.abs(ov))),
                         selects_line=bool(np.max(np.abs(ov)) > 0.999)))
res = dict(potential_scan=rows,
           cubic_selects_line_for_all_c_nonzero=all(r["selects_line"] for r in rows if r["c"] != 0 and r["l2"] == 0))
# (2) gap
Bs = 0.002085777734907968; target = 12.8
N_needed = target ** 2 * 8 * np.pi / (16 * np.pi * Bs)
naive = 405 * (2 + 16) + 64 * (14.36 + 16)          # 16 doublers x Dirac weight 2 = 32 per Dirac -> 16 per Weyl
res["G_gap"] = dict(scalar_equivalents_needed=N_needed, light_spectrum_all_lattice=3292.2, ratio_needed=N_needed / 3292.2,
                    naive_fermion_upper=naive, Mbar_a_naive=float(np.sqrt(naive * 2 * Bs)))
print(json.dumps({k: v for k, v in res.items() if k != "potential_scan"}, indent=1))
for r in rows: print(r)
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12832_flag_potential.json"), "w"), indent=1)
