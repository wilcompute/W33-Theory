r"""Pass 12822 -- lattice of 10-exchange sites: symmetric (SMG) phase versus Spin(10)-breaking condensation.
Site Hamiltonian (pass 12821c): H_x = -(C11 - C10) = -(1/2) sum_i X_i(x)^2, X_i = P_i + K_i (so(11)/so(10) generators),
unique singlet ground |g> at -136, the 10 at -127 (gap 9).  Exchange of the same heavy 10 between sites, with mediator
propagator G = (M^2 - kappa Laplacian)^(-1), adds  -J sum_<xy> X(x).X(y),  J/U ~ kappa/M^2 (U = on-site strength = 1 here).
Exact local data: X_i|g> lies entirely in the 10 level; sum_i ||X_i g||^2 = <g| sum X^2 |g> = 2*136 = 272.
Static susceptibility per component chi = 2 |<10_i|X_i|g>|^2 / 9 = 2*(272/10)/9.
Mean-field (RPA) instability of the symmetric phase:  z J chi = 1.
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(ROOT, "data", "explore_pass12821_so11_casimir.json")))
E0 = d["E_ground"]; gap = d["exact_gap_rigorous"]
sumX2 = -2 * E0                    # <g| sum_i X_i^2 |g> = 2 (C11 - C10) = 272
chi = 2 * (sumX2 / 10) / gap
res = dict(E0=E0, gap=gap, sum_X2_ground=sumX2, chi_per_component=chi,
           J_c_mean_field={f"z={z}": 1 / (z * chi) for z in (2, 4, 6, 8, 12)},
           comparison_pair_only=dict(note="pair-only quartic: gap 4.768; full 10-exchange gap 9"))
# minimal mediator: J/U = kappa/M^2 with nearest-neighbour lattice propagator expansion; SMG needs kappa/M^2 < 1/(z chi)
res["mediator_condition_cubic"] = f"kappa/M_10^2 < {1/(6*chi):.4f}  (z=6)"
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12822_smg_lattice.json"), "w"), indent=1)
