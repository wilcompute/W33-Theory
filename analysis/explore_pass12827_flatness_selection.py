r"""Pass 12827b -- can a local cycle/curvature term select 3D against the fermion preference for tree-like graphs?
Energy per site: E = -34 T(G) + (term),  34 = (96 - 28)/2 fermion-minus-boson comparator dof (parallel 00e448872),
T(G) = Tr sqrt(6 - A)/N (6-regular).  Candidates: cubic Z^3, 6-regular tree (Kesten-McKay), disjoint K_{6,6} clusters.
 (a) linear square reward  -K * squares/site : is there any K for which cubic beats BOTH tree and clusters?
 (b) Regge-type flatness penalty  lambda * sum_edges (n_sq(e) - 4)^2 / N : cubic is flat (each edge in 4 squares);
     tree has n_sq = 0, K_{6,6} has n_sq = 25.  Threshold lambda_c for cubic to win.
 (c) among hypercubic lattices Z^d (degree 2d) each edge lies in 2(d-1) squares: n_sq = 4 <=> d = 3.
"""
import json, os
import numpy as np
from scipy import integrate
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = 6
# cubic: BZ average of sqrt(6 - 2 sum cos k)
n = 160; k = (np.arange(n) + 0.5) * 2 * np.pi / n
K1, K2, K3 = np.meshgrid(k, k, k, indexing="ij")
T_cubic = float(np.mean(np.sqrt(6 - 2 * (np.cos(K1) + np.cos(K2) + np.cos(K3)))))
# tree: Kesten-McKay density for degree d on [-2sqrt(d-1), 2sqrt(d-1)]
r = 2 * np.sqrt(d - 1)
km = lambda x: d * np.sqrt(4 * (d - 1) - x * x) / (2 * np.pi * (d * d - x * x))
T_tree = float(integrate.quad(lambda x: np.sqrt(d - x) * km(x), -r, r, limit=200)[0])
norm_tree = float(integrate.quad(km, -r, r)[0])
# K66: eigenvalues 6, -6, 0 (x10) on 12 vertices
T_k66 = float((np.sqrt(0) + np.sqrt(12) + 10 * np.sqrt(6)) / 12)
sq = dict(cubic=3.0, tree=0.0, k66=225 / 12)               # 4-cycles per site
nsq_edge = dict(cubic=4, tree=0, k66=25)
edges_per_site = 3.0
deficit = {g: edges_per_site * (nsq_edge[g] - 4) ** 2 for g in nsq_edge}
T = dict(cubic=T_cubic, tree=T_tree, k66=T_k66)
E0 = {g: -34 * T[g] for g in T}
# (a) linear reward: cubic beats tree iff K*3 > 34(T_tree - T_cubic) ; beats K66 iff 34(T_cubic - T_k66) > K*(sq_k66 - 3)
K_low = 34 * (T_tree - T_cubic) / 3; K_high = 34 * (T_cubic - T_k66) / (sq["k66"] - 3)
# (b) Regge penalty
lam_tree = 34 * (T_tree - T_cubic) / deficit["tree"]
lam_k66 = 34 * (T_cubic - T_k66) / deficit["k66"] if T_cubic < T_k66 else None
res = dict(T=T, KM_normalisation=norm_tree, energy_no_term=E0, squares_per_site=sq,
           linear_window=dict(K_min_beat_tree=K_low, K_max_beat_k66=K_high, window_exists=K_low < K_high),
           regge=dict(deficit_per_site=deficit, lambda_c_vs_tree=lam_tree, lambda_c_vs_k66=lam_k66,
                      statement="cubic is the unique zero-deficit candidate; any lambda above lambda_c selects it"),
           hypercubic_squares_per_edge={dd: 2 * (dd - 1) for dd in range(1, 7)})
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12827_flatness_selection.json"), "w"), indent=1)
