r"""Pass 12838c -- what the scheme-independent anomaly coefficients imply for inflation.
(1) Anomaly-driven (Starobinsky 1980) de Sitter: trace of Einstein's equation with <T> = (c W^2 - a E)/16 pi^2, de Sitter
    W = 0, E = 24 H^4, R = 12 H^2:  12 H^2 Mbar^2 = 24 a H^4 / 16 pi^2  ->  H^2 = 8 pi^2 Mbar^2 / a.
(2) Weyl^2 correction to the tensor spectrum during ordinary inflation ~ beta_W H^2 / Mbar^2,
    beta_W = (c/16 pi^2) ln(Lambda^2/H^2), at H = 1e13 GeV, Lambda = 2.5e17 GeV.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
a, c = 20.4375, 24.875; Mbar = 2.435e18
H_anom = np.pi * Mbar * np.sqrt(8 / a)
H_inf, Lam = 1e13, 2.5e17
beta = c / (16 * np.pi ** 2) * np.log(Lam ** 2 / H_inf ** 2)
r_bound_H = Mbar * np.pi * np.sqrt(2.1e-9 * 0.036 / 2)          # H_* from r < 0.036
res = dict(H_anomaly_driven_GeV=float(H_anom), H_over_Mbar=float(H_anom / Mbar), H_max_from_r_bound_GeV=float(r_bound_H),
           weyl_correction_tensor_fraction=float(beta * H_inf ** 2 / Mbar ** 2), beta_W=float(beta))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12838_anomaly_inflation.json"), "w"), indent=1)
