"""Pass 13171 D: strengths again.  If energy is a square, H = Q^2, every fermion kind has a boson partner (as far as this survives up to space-time particles: an ASSUMPTION).
Then above the partner mass M_S the known slopes with partners hold (second order), below the standard ones.  Input: weak and light at MZ.  Output: colour at MZ, as function of ONE number M_S.
 variant 'split': only the spin-1/2 partners at M_S, scalars at the meeting point.   Tops' and Higgs pull neglected (shifts colour by about -0.001..-0.002)."""
import json
import numpy as np
from scipy.optimize import brentq
MZ = 91.19; ai = np.array([59.02, 29.57, 8.475]); L = np.log(10)
SM = (np.array([41 / 10, -19 / 6, -7.]), np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]))
MS = (np.array([33 / 5, 1., -3.]), np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14.]]))
SP = (np.array([9 / 2, -7 / 6, -5.]), np.array([[104 / 25, 18 / 5, 44 / 5], [6 / 5, 106 / 3, 12], [11 / 10, 9 / 2, 22.]]))


def run(x, c, t, steps=120):
    a = 1 / x; h = t / steps; f = lambda a: a ** 2 / (2 * np.pi) * (c[0] + c[1] @ a / (4 * np.pi))
    for _ in range(steps): a = a + h * f(a + h * f(a) / 2)
    return 1 / a


def ends(a3, lM, c):
    x = run(np.array([ai[0], ai[1], 1 / a3]), SM, lM * L - np.log(MZ)); g = lambda t: (lambda y: y[0] - y[1])(run(x, c, t)); t = brentq(g, 1, 38); y = run(x, c, t); return y[2] - y[0], lM + t / L, y[0]


if __name__ == "__main__":
    out = []
    for name, c in (("partners", MS), ("split", SP)):
        for lM in (2., 3., 3.5, 4., 5., 6., 8., 10.):
            try: a3 = brentq(lambda a: ends(a, lM, c)[0], .06, .16); _, lU, inv = ends(a3, lM, c); out.append(dict(kind=name, log10_MS=lM, colour=a3, log10_meeting=lU, inverse_strength=inv, log10_life_years=float(np.log10(1.0e35) + 4 * (lU - 16) + 2 * np.log10(inv / 25)))); print({k: round(v, 4) if type(v) != str else v for k, v in out[-1].items()})
            except ValueError as e: print(name, lM, "no meeting", e)
    fit = {}
    for name, c in (("partners", MS), ("split", SP)):
        for tag, a3 in (("measured", .118), ("low", .1160), ("high", .1200)):
            try: lM = brentq(lambda l: ends(a3, l, c)[0], 2, 12); fit[name + "_" + tag] = [lM, ends(a3, lM, c)[1]]
            except ValueError: fit[name + "_" + tag] = None
    print(fit); json.dump(dict(rows=out, fit=fit), open("../data/toe_pass13171_strength.json", "w"), indent=1)
