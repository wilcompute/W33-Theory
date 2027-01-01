"""Pass 13184 C: size of the circle.  V(R) = C/R^4 + 2 pi R rho + T.  C: winding energy (one real state, no turn: -Gamma(5/2)/pi^(5/2) zeta(5)/(2 pi R)^5 per volume, minus for bosons).  rho: energy of the five-dimensional volume = free constant in a law of given volume.  T: tension of the point where the families sit.
 flat and at rest: V = 0 and V' = 0 -> rho = 2C/(pi R^5), T = -5C/R^4.  a: states with 78 labels, b: with 27, n: neutral; gravity 5, carriers 3."""
import json
import numpy as np
k = np.arange(1, 2001.); z5 = (k ** -5).sum(); t78 = np.where(k % 3 == 0, 78., -3.); t27 = np.where(k % 3 == 0, 27., 0.); K = 1.32934 / np.pi ** 2.5 / (2 * np.pi) ** 4
def C(a, b, n, turn=True): A, F = (t78, t27) if turn else (78., 27.); return float(K * ((n - 5 + (a - 3) * A + b * F) / k ** 5).sum())
if __name__ == "__main__":
    o = {}
    for a, b in ((4, 0), (12, 8), (16, 8)):
        n = next(m for m in range(0, 200, 4) if C(a, b, m) > 0); c = C(a, b, n); Mx = 1.04e17; iR = 3 * Mx; T = 5 * c * iR ** 4; V2 = 20 * c * iR ** 4; o["%d,%d" % (a, b)] = dict(neutral_needed=n // 4, C=c, tension_scale_GeV=T ** .25, rho_scale_GeV=(2 * c / np.pi * iR ** 5) ** .2, size_mode_mass_GeV=float(np.sqrt(V2 * 2 / 3) / 2.435e18), curvature=V2)
    print(json.dumps(o)); json.dump(o, open("../data/toe_pass13184_tension.json", "w"), indent=1)
