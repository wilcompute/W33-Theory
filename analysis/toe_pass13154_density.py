"""Pass 13154e: ripples of density from quiet births.  A world whose growth slows a little: S(n) = entanglement of the horizon = 8 pi^2 M^2 / H^2, n = ln(size).  Slowness e = (dS/dn) / (2 S).
Ripple of density R:  R'' + (3 - e + (ln e)') R' + (k / a H)^2 R = 0;  born at the fixed true length L of texts in the quietest state, then followed until frozen.
Claim: strength P = 2 / (dS/dn at horizon crossing), slope of the pattern = - d ln(dS/dn)/dn.  Gravity ripples: 16 / S.
Two worlds: 'steady' S grows by equal amounts;  'late' gain grows as 1/(steps left)^2.     usage: density.py"""
import json

import numpy as np
from scipy.integrate import solve_ivp

out = {}
for name in ("steady", "late"):
    S0 = 1.0 if name == "steady" else 40.0
    # n runs from 0; end of growth at n = 60
    if name == "steady":
        g = lambda n: 1 / 60 + 0 * n
        S = lambda n: S0 + n / 60
        dlg = lambda n: 0.0 * n
    else:
        g = lambda n: 30 / (60 - n) ** 2
        S = lambda n: S0 + 30 * (1 / (60 - n) - 1 / 60)
        dlg = lambda n: 2 / (60 - n)
    eps = lambda n: g(n) / (2 * S(n))
    H = lambda n: S(n) ** -0.5  # units
    for grain in (0.05, 0.02):  # length of a text / horizon at n = 5
        L = grain / H(5.0)
        rows = []
        for nc in (5.0, 7.0, 9.0, 11.0):
            k = np.exp(nc) * H(nc)
            nb = np.log(k * L)  # born when a / k = L
            w = lambda n: k / (np.exp(n) * H(n))
            fr = lambda n, y: [y[1], -(3 - eps(n) + dlg(n) - 2 * eps(n)) * y[1] - w(n) ** 2 * y[0]]
            # (ln e)' = (ln g)' - (ln S)' = dlg - 2 e
            # quiet: action (1/2) a^3 z H R'^2, z = 2 e M^2; |R|^2 = 1 / (2 z a^3 H w), R' = -i w R;  M^2 = S H^2 / 8 pi^2 = 1 / 8 pi^2
            z = 2 * eps(nb) / (8 * np.pi**2)
            r0 = 1 / np.sqrt(2 * z * np.exp(3 * nb) * H(nb) * w(nb))
            q = solve_ivp(fr, (nb, nc + 9), [r0 + 0j, -1j * w(nb) * r0], rtol=1e-9, atol=1e-14 * r0, method="DOP853")
            assert q.success
            P = k**3 / (2 * np.pi**2) * abs(q.y[0, -1]) ** 2
            rows.append([nc, float(P), float(P * g(nc) / 2), float(eps(nc)), float(-dlg(nc))])
        slope = [float((np.log(b[1]) - np.log(a[1])) / (b[0] - a[0] + np.log(H(b[0]) / H(a[0])))) for a, b in zip(rows, rows[1:])]
        out[f"{name}_{grain}"] = dict(rows=rows, slope=slope)
        print(name, grain, "P x gain / 2:", [round(r[2], 3) for r in rows], "slope", np.round(slope, 4), "from gain", np.round([r[4] for r in rows], 4), "slowness", round(rows[0][3], 5))
As, ns, r = 2.1e-9, 0.965, 0.036
gain = 2 / As
out["sky"] = dict(gain=gain, growth_of_gain=1 - ns, S_min=16 / (r * As), share_max=gain / (16 / (r * As)))
print(out["sky"])
json.dump(out, open("../data/toe_pass13154_density.json", "w"), indent=1)
