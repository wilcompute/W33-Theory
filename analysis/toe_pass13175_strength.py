"""Pass 13175 C: strengths with the left-right step, no partners.  SM up to M_R; SU(3)xSU(2)LxSU(2)RxU(1) from M_R to M_U; all equal at M_U.  First order (second order below M_R).
 content above M_R: 3 families of 16, nb Higgs bidoublets, nr right-handed doublets, nl left-handed doublets (all from the third kind of the 27s; nl=nr when left and right are alike)."""
import json
import numpy as np
from toe_pass13170_strength import low, ai, MZ
from scipy.optimize import brentq
def sol(nb, nr, nl, a0=ai):
    b3, bL, bR, bX = -7., -22 / 3 + 4 + nb / 3 + nl / 6, -22 / 3 + 4 + nb / 3 + nr / 6, 4 + (nr + nl) / 4
    def F(t):
        x = low(a0, t, 80); tU = (x[1] - x[2]) / (bL - b3) * 2 * np.pi; inv = x[2] - b3 * tU / (2 * np.pi); R = inv + bR * tU / (2 * np.pi); X = inv + bX * tU / (2 * np.pi); return x[0] - (.6 * R + .4 * X), tU, inv
    ts = np.linspace(2, 38, 200); v = [F(t)[0] for t in ts]
    for i in range(199):
        if v[i] * v[i + 1] < 0: t = brentq(lambda t: F(t)[0], ts[i], ts[i + 1]); _, tU, inv = F(t); return dict(bidoublets=nb, right=nr, left=nl, log10_MR=float(np.log10(MZ) + t / np.log(10)), log10_MU=float(np.log10(MZ) + (t + tU) / np.log(10)), inverse=float(inv))
    return dict(bidoublets=nb, right=nr, left=nl, log10_MR=None)
if __name__ == "__main__":
    out = [sol(nb, nr, nl) for nb in (1, 2, 3) for nr, nl in ((1, 0), (2, 0), (3, 0), (1, 1), (2, 2), (3, 3))]; [print(x) for x in out]
    s = sol(1, 1, 0, ai + np.array([0, 0, .5])); print("colour 0.111 instead:", s); json.dump(out, open("../data/toe_pass13175_strength.json", "w"), indent=1)
