"""Pass 13093: do the coupling half (finite links: 1/alpha_Y = 20 pi, 1/alpha_2 = 46, 1/alpha_3 = 45, at one scale) and the flavour half
(SU(2)_R at v' = 1e12 GeV, partner 45s and 10s at the fitted masses) fit together?  One loop.  Control: Standard Model only."""
import json, math
import numpy as np
from scipy.optimize import brentq
z = [o for o in json.load(open("nome_test.json")) if o["L"] == 3e16 and not o["fixed"]][0]["z"]; M, st, r, k = math.exp(z[0]), z[1], math.exp(z[6]), math.exp(z[7])
import independent as I
S = np.diag([1, math.exp(-st), math.exp(-2 * st)]); a = np.array(z[3:6])**3; mu = z[2]**3
MD = sorted(abs(np.linalg.eigvalsh(r * M * (S + mu * np.eye(3) + 1j * I.cross(a))))); MDel = sorted(abs(np.linalg.eigvalsh(r * k * M * (3 * S + I.circ(a))))); MU = sorted(np.diag(S) * M)
t = lambda m: math.log(m); vp = 1e12; tw = 2 * math.pi; gp2 = (.534498 * math.sqrt(.6))**2; A0 = dict(Y=4 * math.pi / gp2, a2=4 * math.pi / .55157**2, a3=4 * math.pi / .6052**2)
def inv(q, partners=True, LR=True):
    l = math.log(q / vp); Y, a2, a3 = A0["Y"], A0["a2"], A0["a3"]
    if not LR or q < vp: Y -= 41 / 6 / tw * l; a2 += 19 / 6 / tw * l; a3 += 7 / tw * l
    else: Y += (19 / 6 - 3) / tw * l; a2 += 19 / 6 / tw * l; a3 += 7 / tw * l
    if partners:
        for m in MU:
            x = max(0, math.log(q / max(m, vp))); Y -= 80 / 9 / tw * x; a2 -= 16 / 3 / tw * x; a3 -= 16 / 3 / tw * x     # one Weyl 45: T = 8
        for m in MD: x = max(0, math.log(q / max(m, vp))); Y -= 4 / 9 / tw * x; a3 -= 2 / 3 / tw * x                         # D + D^c
        for m in MDel: x = max(0, math.log(q / max(m, vp))); Y -= 2 / 3 / tw * x; a2 -= 2 / 3 / tw * x                       # real bidoublet
    return Y, a2, a3
if __name__ == "__main__":
    print("partner masses U/Q %s D %s Delta %s" % tuple(["%.1e" % m for m in v] for v in (MU, MD, MDel))); out = dict(MU=MU, MD=MD, MDelta=MDel, link=dict(Y=20 * math.pi, a2=46., a3=45.), rows={})
    for n, kw in (("Standard Model only (control)", dict(partners=False, LR=False)), ("left-right, no partners", dict(partners=False)), ("left-right + fitted partners", {})):
        f = lambda x: inv(math.exp(x), **kw)[0] - 20 * math.pi; lo, hi = math.log(1e12), math.log(2e18)
        q = math.exp(brentq(f, lo, hi)) if f(lo) * f(hi) < 0 else None; v = inv(q, **kw) if q else None; w = inv(3e16, **kw); out["rows"][n] = dict(scale=q, at=v, at3e16=w); print(n, "| 1/alpha_Y = 20 pi at", "%.2e" % q if q else "never", "| there", None if v is None else np.round(v, 1), "| at 3e16", np.round(w, 1), "| 3/5 rule at 3e16: 1/a1 = %.1f" % (.6 * w[0]))
    json.dump(out, open("join_couplings.json", "w"), indent=1)
