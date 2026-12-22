"""Pass 13064: the ALP's photon coupling.  Six chiral Delta pairs (two SU(2)_L doublets each, charges (0,-1) and (+1,0)) give the
electromagnetic anomaly E = sum over chiral Weyl components of Q^2 = 6 pairs x 2 doublets x (0^2 + 1^2) = 12; no QCD anomaly.
g_agg = alpha E / (2 pi f).  f = M_Delta / y with M_Delta ~ 1.9e8 GeV; baryogenesis needs f <= 8e8 GeV.  Bounds: CAST and horizontal-branch
stars g < 6.6e-11 / GeV (m <~ meV); the ALP is nearly massless (Z12: Phi^12 gives ~1e-23 eV).  Reach: BabyIAXO ~ 1.5e-11, IAXO ~ 4e-12."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
alpha = 1 / 137.036; E = 6 * 2 * 1; import math
g = lambda f: alpha * E / (2 * math.pi * f)
f_min_cast = alpha * E / (2 * math.pi * 6.6e-11)
O = dict(E=E, g_at={f"{f:.1e}": g(f) for f in (6.2e7, 1.87e8, 4e8, 8e8)}, f_min_from_CAST=f_min_cast, window_f=[f_min_cast, 8e8],
         window_g=[g(8e8), 6.6e-11], babyiaxo=1.5e-11, iaxo=4e-12)
print(json.dumps(O, indent=1)); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13064.json"), "w"), indent=1)
