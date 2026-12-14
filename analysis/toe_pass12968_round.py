"""Pass 12968 (Claude track): 4D light-adjoint model (Pass 12967) predictions and consistency with lambda(mu0) = 0.
(a) Proton lifetime p -> e+ pi0 from gauge bosons, scaled from Pass 12950 (5e36 yr at M = 1.9e16, alpha_G^-1 = 37.3) as M^4 alpha_G^-2,
    at the two-loop light-adjoint point M = 1.26e16, alpha_G^-1 = 33.3.
(b) Light weak triplet at mu0 with superpotential lam_T H_u T H_d: tree-level matching Delta lambda = (lam_T^2/2) sin^2(2 beta) =
    lam_T^2/2 at tan beta = 1.  lambda(mu0) = 0 must hold to the precision set by the M_t error: Delta lambda_allowed =
    |d lambda(mu)/d M_t| at mu0 x sigma(M_t) (PDG 2026 0.27 GeV; FUT closure 0.30 GeV) -> lam_T bound.  NNLO-calibrated pipeline (Pass 12685).
(c) Tuning count for the 4D model: light doublet (1), triplet at mu0 (1), octet at ~6e12 (1) below a GUT-scale adjoint mass."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
tau0, M0, a0 = 5e36, 1.9e16, 37.3
M, aG = 1.26e16, 33.3
res["proton_tau_epi0_yr"] = tau0 * (M / M0) ** 4 * (aG / a0) ** 2
res["SuperK_limit_yr"] = 2.4e34; res["HyperK_20yr_reach_yr"] = 1e35
G85 = {"__name__": "x", "__file__": os.path.join(HERE, "toe_pass12685_intermediate_scale_suite.py")}
exec(open(os.path.join(HERE, "toe_pass12685_intermediate_scale_suite.py"), encoding="utf-8").read().split("res = {}")[0], G85)
initial, beta_sm, mu0f, OFF3 = G85["initial"], G85["beta_sm"], G85["mu0"], G85["OFF3"]
def lam_at(Mt, mu):
    y0 = initial(Mt); Mt0 = Mt - OFF3
    s = solve_ivp(lambda t, y: beta_sm(*y), (0, math.log(mu / Mt0)), y0, rtol=1e-10, atol=1e-13)
    return s.y[4, -1]
z = mu0f(172.60)
dl = (lam_at(172.70, z) - lam_at(172.50, z)) / 0.2
res["mu0"] = z; res["dlambda_dMt_at_mu0"] = dl
for lab, sig in (("PDG2026 0.27", 0.27), ("FUT closure 0.30", 0.30)):
    dlam = abs(dl) * sig
    res[f"Delta_lambda_allowed_{lab}"] = dlam
    res[f"lambda_T_max_{lab}"] = math.sqrt(2 * dlam)
res["tunings_4D_model"] = ["light doublet pair (parallel lambda = 1.6286)", "weak triplet at mu0 ~ 5e10", "colour octet at ~6e12"]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12968_round.json"), "w"), indent=1)
