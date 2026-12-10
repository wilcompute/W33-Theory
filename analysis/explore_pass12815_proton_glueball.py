r"""Pass 12815d -- (a) proton safety of the explicit model through D masses from the trinification-breaking singlet vev;
(b) relic abundance of the hidden SO(8) glueballs.

(a) The Yukawa invariant contains N D D^c with N the (1,3,3b) singlet whose vev breaks SU(3)_L x SU(3)_R.  The space-group rule
gives the D mass matrix the family texture; with the instanton ratio |b|/a ~ 0.7 (lepton fit) every D gets M_D ~ lam <N>.
D exchange must not exceed the gauge-boson rate: lam_QQD lam_QLD / M_D^2 <= 0.8 / (10^15.9 GeV)^2 (pass 12814).
The heavy trinification vectors get M_V = g <N>; with g = 0.52 and M_V = 0.88 mu* = 10^15.84 GeV this fixes <N>.
(b) Cannibal freeze-out estimate: Y_gb = (s_h/s)/x_c with x_c ~ 10, m_0 = 5.3 Lambda_8 (0++ glueball), s_h/s = (g_h/g_*) xi^3.
Omega h^2 = m_0 Y_gb * 2.743e8 / GeV.  Gives the hidden-to-visible temperature ratio xi required for Omega h^2 = 0.12.
"""
import json, os
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
gS = 0.52; MV = 10 ** 15.84; N = MV / gS
out = {}
for lam in (0.3, 0.5, 1.0):
    MD = lam * 0.7 * N
    lam2_max = 0.8 * (MD / 10 ** 15.9) ** 2
    out[f"lam_{lam}"] = dict(log10_N=float(np.log10(N)), log10_MD=float(np.log10(MD)), max_lamQQD_lamQLD=float(lam2_max), safe_with_lam_squared=bool(lam * lam <= lam2_max))
    print("lam", lam, out[f"lam_{lam}"])
L8 = 10 ** 3.104; m0 = 5.3 * L8
gstar, gh, xc = 106.75, 2 * 28, 10.0
Y = 0.12 / (m0 * 2.743e8)
xi = (Y * xc * gstar / gh) ** (1 / 3)
out["glueball"] = dict(Lambda8_GeV=L8, m0_GeV=m0, Y_required=Y, xi_required=float(xi),
                       stability="decays only through M_s-suppressed operators: tau ~ M_s^8/m^9 >> age of universe")
print(out["glueball"])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12815_proton_glueball.json"), "w"), indent=1)
