"""Pass 13030, part 2.  The partner matrix S as a three-site circulant (clock-orbit partners, Pass 13029): eigenvalues
S_n = s0 + 2 s cos(phi + 2 pi n/3).  Solve for (s0, s, phi) from the fitted ratios; delta = s0/s - 1 and sqrt3 phi measure the departure
from flavour democracy (s0 = s, phi = 0: eigenvalues 3s, 0, 0)."""
import json, math, os
import numpy as np
from scipy.optimize import fsolve
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys; sys.path.insert(0, os.path.join(ROOT, "analysis"))
from toe_pass13022_protect import S
s = np.sort(np.diag(S))[::-1]; t = s / s.sum() * 1.0
f = lambda v: [v[0] + 2 * v[1] * math.cos(v[2] + 2 * math.pi * n / 3) - t[n] for n in range(3)]
v = fsolve(f, [.33, .33, -.001]); d = v[0] / v[1] - 1; q = math.sqrt(3) * v[2]
O = dict(ratios=(s / s[0]).tolist(), s0=v[0], s=v[1], phi=v[2], delta=d, sqrt3_phi=q, cancellation=(d + q) / d, residual=float(np.abs(f(v)).max()))
print(O); json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13030_circulant.json"), "w"), indent=1)
