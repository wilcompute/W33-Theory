r"""Pass 12816d -- a cold hidden SO(8) sector from purely gravitational production.
If the hidden sector couples to the visible one only through gravity (true for the explicit model: no shared gauge charges,
no anomalous U(1)), it is populated by graviton-mediated freeze-in during reheating: Y_h = c N_h (T_rh/M_P)^3, c ~ 1e-3..1e-2
(order of magnitude; massless final states, reduced M_P).  Hidden gluons/gauginos self-thermalise: rho_h/rho = 4.2 Y_h,
(T_h/T)^4 = 4.2 Y_h g*/g_h, s_h/s = (g_h/g*) (T_h/T)^3.  Glueball cannibal freeze-out needs s_h/s = x_c Y_gb with
Y_gb = 0.12/(m0 * 2.743e8 GeV^-1) (pass 12815).  Solve for T_rh.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
Mp = 2.435e18; gstar = 106.75; gh = 2 * 28 + 7 / 8 * 2 * 28; Nh = 56; xc = 10
m0 = 5.3 * 10 ** 3.104; Ygb = 0.12 / (m0 * 2.743e8); need = xc * Ygb
out = dict(sh_over_s_needed=need, rows=[])
for c in (1e-3, 3e-3, 1e-2):
    # s_h/s = (gh/g*) (4.2 Y g*/gh)^(3/4) with Y = c Nh x^3  ->  solve for x = T_rh/M_P
    Yh_needed = (need * gstar / gh) ** (4 / 3) * gh / gstar / 4.2
    x = (Yh_needed / (c * Nh)) ** (1 / 3)
    out["rows"].append(dict(c=c, T_rh_GeV=float(x * Mp), xi=float((4.2 * Yh_needed * gstar / gh) ** 0.25)))
    print(out["rows"][-1])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12816_grav_reheat.json"), "w"), indent=1)

# ---- calibrated against Redi, Tesi, Tillmann, arXiv:2011.10565, eq. (11): rho_D/rho_SM = 0.0035 (c_D/g*) (T_R/M_P)^3,
#      c_D = 16 per gauge boson + 4 per Weyl fermion (gaugino); reduced M_P.
cD = 16 * 28 + 4 * 28
gh_s = 2 * 28 + 7 / 8 * 2 * 28
xi_needed = (need * gstar / gh_s) ** (1 / 3)
r_needed = gh_s / gstar * xi_needed ** 4
x = (r_needed / (0.0035 * cD / gstar)) ** (1 / 3)
out["calibrated_RTT"] = dict(c_D=cD, xi=float(xi_needed), r=float(r_needed), T_rh_GeV=float(x * Mp))
print("calibrated (Redi-Tesi-Tillmann):", out["calibrated_RTT"])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12816_grav_reheat.json"), "w"), indent=1)
