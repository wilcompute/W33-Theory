"""Pass 13197 F: the force count with second order terms.  MSSM particles only (recipe R), or with one extra pair of up type quarks at mass mX (case S).  partners at ms, standard two loop coefficients; top coupling kept.
 miss = largest difference of the three inverse strengths at the meeting point of left and hypercharge; allowed: 0.5 at one loop was used before; here the needed heavy correction is quoted."""
import json
import numpy as np
A0 = np.array([59.01, 29.59, 8.44]); MZ = 91.19
SM = (np.array([41 / 10, -19 / 6, -7.]), np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]), np.array([17 / 10, 3 / 2, 2.]))
MS = (np.array([33 / 5, 1., -3.]), np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]]), np.array([26 / 5, 6., 4.]))
UU = (np.array([8 / 5, 0, 1.]), np.array([[128 / 75, 0, 128 / 15], [0, 0, 0], [16 / 15, 0, 34 / 3]]))          # one vector pair of up type singlets
def run(ms, mX=None, top=True, two=True, n=1500):
    a = A0.copy(); t = np.log(MZ); h = np.log(1e18 / MZ) / n; y = .93; R = []
    for _ in range(n):
        mu = np.exp(t); b, B, c = (SM if mu < ms else MS); b, B = b.copy(), B.copy()
        if mX and mu > mX and mu > ms: b += UU[0]; B = B + UU[1]
        g2 = 4 * np.pi / a; da = -b / 2 / np.pi - ((B @ g2 - (c * y * y if top else 0)) / 32 / np.pi ** 3 * 1. if two else 0)
        k = (4.5 * y * y - np.array([17 / 20, 9 / 4, 8]) @ g2) if mu < ms else (6 * y * y - np.array([13 / 15, 3, 16 / 3]) @ g2); y *= np.exp(h * k / 16 / np.pi ** 2); a = a + da * h; t += h; R.append((np.ptp(a), np.exp(t), *a))
        if a.min() < 1: break
    R = np.array(R); i = np.argmin(np.abs(R[:, 2] - R[:, 3])); j = np.argmin(R[:, 0]); return dict(ms=ms, mX=mX, two=two, M12=float(R[i, 1]), strong_gap=float(R[i, 4] - R[i, 2]), best_miss=float(R[j, 0]), best_M=float(R[j, 1]), inv=float(R[j, 2:].mean()))
if __name__ == "__main__":
    o = [run(ms, mX, two=tw) for tw in (False, True) for mX in (None, 1e16, 1e14, 1e12) for ms in (1e3, 3e3, 1e4, 3.5e4, 1e5)]
    for r in o: print({k: (float("%.3g" % v) if isinstance(v, float) else v) for k, v in r.items()})
    json.dump(o, open("../data/toe_pass13197_forces.json", "w"), indent=1)
