"""Pass 13178 E: strengths with partners and two heights 1/16 (or 1/8, 1) apart.  unknown: partner mass M_S, meeting scale M_U, strength there.  three measured strengths fix them (no prediction); predicted then: proton lifetime by carriers, and whether M_S is allowed.
 second order up to M_2 (the lower height), first order between M_2 and M_U = M_1.  above M_2: SU(3)xSU(2)LxSU(2)RxU(1), 3 families, nb pairs of Higgs doublets, nr+nr right doublets.  strength 3 varied by its error."""
import json
import numpy as np
from scipy.optimize import fsolve
from toe_pass13170_strength import ai, MZ
from toe_pass13176_scales import tau
b0, B0 = np.array([41 / 10, -19 / 6, -7]), np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]); b1, B1 = np.array([33 / 5, 1, -3]), np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]])
def run(a, b, B, t, n=60):
    h = t / n; f = lambda a: a * a / 2 / np.pi * (b + B @ a / 4 / np.pi)
    for _ in range(n): k = f(a); a = a + h * f(a + h * k / 2)
    return a
def sol(ratio, nb, nr, a3=0.):
    A = 1 / (ai + np.array([0, 0, a3])); c = np.array([-3., nb, nb + nr, 6 + 1.5 * nr]); T = np.log(ratio)
    def g(v): a = run(run(A, b0, B0, v[0]), b1, B1, v[1]); i = v[2]; top = i + c * T / 2 / np.pi; return [top[0] - 1 / a[2], top[1] - 1 / a[1], .6 * top[2] + .4 * top[3] - 1 / a[0]]          # 1/a falls with b going up
    best = None
    for s in (1., 3., 5., 8.):
        v, _, ok, _m = fsolve(g, [s, 32 - s - T, 24.], full_output=True)
        if ok == 1 and v[1] > 5: best = v; break
    if best is None: return None
    MS = MZ * np.exp(best[0]); M2 = MS * np.exp(best[1]); return dict(ratio=ratio, bidoublets=nb, right=nr, MS_GeV=float(MS), M2=float(M2), MU=float(M2 * ratio), inverse=float(best[2]), tau=float(tau(M2 * ratio, 1 / best[2], AR=2.5)))
if __name__ == "__main__":
    out = [sol(r, nb, nr) for r in (1, 8, 16) for nb, nr in ((1, 1), (1, 2), (2, 1), (2, 2), (3, 1), (3, 3))]
    for o in out: print({k: ("%.3g" % v) for k, v in o.items()} if o else None)
    e = [sol(16, 1, 1, x) for x in (-.13, .13)]; print("colour strength +-2 sigma:", [x and "%.3g" % x["MS_GeV"] for x in e]); json.dump(dict(rows=out, error=e), open("../data/toe_pass13178_partners.json", "w"), indent=1)
