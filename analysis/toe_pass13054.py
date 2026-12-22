"""Pass 13054 (analytic parts).
(C) Radiative partner mass from a family gauge boson.  A vector boson of a horizontal SU(2)_F/SU(3)_F with coupling g_F, mass M_X, connecting
    partner 0 (tree mass S0) to partner 1: finite one-loop mass S1 = (g_F^2/16 pi^2) 4 C S0 F(x), x = M_X^2/S0^2, F(x) = x ln x/(x - 1)
    (subtracted so that the symmetric limit gives no mass), C = 1/2 for the off-diagonal generators.  Coefficient f = 4 C F(x).  For what
    mass ratio is f = 1 (Pass 13053's match), and what does the second step require?
(D) Baryon-asymmetry source.  Pass 13018-19: a primordial right-handed electron charge 1e-9 of the entropy at T ~ 2-4e5 GeV, from a rolling
    CP-odd scalar with phidot/f ~ 900 GeV and f < 8e8 GeV.  (i) The Nelson-Barr CP-breaking scalar has mass of the CP-breaking scale and
    freezes when H ~ m: compute the freezing temperature for m >= 1e8 GeV.  (ii) A field still rolling at 3e5 GeV needs m <~ H(3e5 GeV).
    (iii) Axiogenesis (Co-Harigaya) with a QCD axion: f in [f_SN, 8e8] GeV gives m_a = 5.7 meV (1e9/f).
(E) Large ('dark') dimension against the heterotic completion: one circle of radius R with the rest at the string length gives
    M_P^2 ~ (2 pi)^6 M_s^3 R / g_s^2.  For R = 1 micron, M_s ~ ?  Compare with the heaviest partner S0 = 1.75e17 GeV, which must lie below M_s."""
import json, math, os
import numpy as np
from scipy.optimize import brentq
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); O = {}
F = lambda x: x * math.log(x) / (x - 1) if abs(x - 1) > 1e-9 else 1.0
C = 0.5
x1 = brentq(lambda x: 4 * C * F(x) - 1, 1e-4, 0.999)
O["radiative"] = dict(F_at_1=F(1.0), f_at_MX_eq_S0=4 * C * F(1.0), x_for_f1=x1, MX_over_S0=math.sqrt(x1),
                      f_range={f"{r}": 4 * C * F(r * r) for r in (0.1, 0.3, 0.54, 1.0, 2.0, 5.0)})
print(f"(C) f = 4 C F(x): f(M_X = S0) = {4*C*F(1):.2f}; f = 1 needs M_X/S0 = {math.sqrt(x1):.3f};", {k: round(v, 3) for k, v in O["radiative"]["f_range"].items()})
print("    second step needs a second boson at 0.54 S1: the hierarchy is moved into the breaking scales, not explained")
Mpl, gstar = 2.435e18, 106.75
H = lambda T: 1.66 * math.sqrt(gstar) * T * T / 1.22e19
Tfreeze = {f"{m:.0e}": math.sqrt(m * 1.22e19 / (1.66 * math.sqrt(gstar))) for m in (1e8, 1e11, 1e13)}
O["NB_freeze_T"] = Tfreeze; O["H_at_3e5"] = H(3e5)
print("(D) Nelson-Barr scalar freezes at T ~", {k: f"{v:.1e}" for k, v in Tfreeze.items()}, f"GeV >> 3e5; a field rolling at 3e5 GeV needs m <~ H = {H(3e5):.1e} GeV")
fSN = 4e8   # a commonly quoted SN1987A bound region f_a >~ (1-4)e8 GeV; take the window edges explicitly
win = {f"{f:.0e}": 5.7e-3 * (1e9 / f) for f in (1e8, 2e8, 4e8, 8e8)}
O["axiogenesis_window_meV"] = {k: v * 1e3 for k, v in win.items()}
print("(D) QCD-axion axiogenesis with f <= 8e8 GeV: m_a (meV) =", {k: round(v * 1e3, 1) for k, v in win.items()}, "; SN1987A allows roughly m_a <~ 15-20 meV")
R = 1e-6 / 1.973e-16     # 1 micron in GeV^-1
for gs in (0.5, 1.0):
    Ms = (gs ** 2 * Mpl ** 2 / ((2 * math.pi) ** 6 * R)) ** (1 / 3); O[f"Ms_dark_dimension_gs{gs}"] = Ms
    print(f"(E) one micron dimension, g_s = {gs}: M_s ~ {Ms:.1e} GeV  vs heaviest partner 1.75e17 GeV -> incompatible by {1.75e17/Ms:.0e}")
json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13054.json"), "w"), indent=1, default=str)
