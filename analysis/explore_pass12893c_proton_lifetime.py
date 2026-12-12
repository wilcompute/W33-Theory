r"""Pass 12893c (step 4) -- gauge-mediated p -> e+ pi0 lifetime from the reproduced threshold solution.
Standard dimension-six estimate (SU(5)-type operator structure; trinification Clebsches assumed O(1)):
  Gamma = m_p/(32 pi f_pi^2) * alpha_H^2 * A_R^2 * (1+D+F)^2 * (g_G^2/M_V^2)^2 * [ (1+|V_ud|^2)^2 + 1 ]
m_p = 0.9383 GeV, f_pi = 0.1304 GeV, D+F = 1.267, |V_ud| = 0.974, alpha_H = 0.0144 GeV^3 (lattice; range 0.010-0.017),
A_R = 2.5 (range 2.0-3.0), alpha_G^-1 = 44.7-45.3 (links), M_V = 6.7-7.5 x 10^15 GeV (archive two-loop / this one-loop).
Class A additionally forbids superpotential (D-exchange) channels exactly (pass 12891a)."""
import json, os, itertools
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
GeV_to_inv_s = 1.519e24; yr = 3.156e7
def tau(MV, aH, AR, aGinv):
    mp, fpi, DF, Vud = 0.9383, 0.1304, 1.267, 0.974
    g2 = 4 * np.pi / aGinv
    G = mp / (32 * np.pi * fpi ** 2) * aH ** 2 * AR ** 2 * DF ** 2 * (g2 / MV ** 2) ** 2 * ((1 + Vud ** 2) ** 2 + 1)
    return 1 / (G * GeV_to_inv_s) / yr
central = tau(7.1e15, 0.0144, 2.5, 45.0)
vals = [tau(MV, aH, AR, aG) for MV, aH, AR, aG in itertools.product((6.7e15, 7.5e15), (0.010, 0.017), (2.0, 3.0), (44.7, 45.3))]
res = dict(tau_central_yr=float(f'{central:.3g}'), tau_range_yr=[float(f'{min(vals):.3g}'), float(f'{max(vals):.3g}')],
           super_K_bound_yr=2.4e34, hyper_K_reach_yr=1e35,
           above_super_K=bool(min(vals) > 2.4e34), within_hyper_K_reach=bool(central < 1.5e35),
           archive_estimate=dict(central=2e35, range=[5e33, 7e36]))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12893c_proton_lifetime.json'), 'w'), indent=1)
