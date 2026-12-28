"""Pass 13114, idea 1, follow-up: why does the magic minimum track the running strong coupling?

With electroweak exchange off and masses negligible the t tbar singlet amplitude depends on ONE number, r = y_t^2/g_3^2.
Find the cheapest r and compare with the Standard Model ratio at many scales; do the same for the lepton angle.
"""
import json, numpy as np
from scipy.optimize import minimize_scalar
import toe_pass13114_magic as m
RS = 1e12
def pure(r, g32=1.0):      # massless kinematics, Yukawa kept, no photon/Z
    r = np.atleast_1d(r); return m.magic(m.amplitude(RS, 1e-3, 0.0, 0.0, 3, 1e-12, g32 / (4 * np.pi), 0.23, np.sqrt(r * g32), 125.0, 91.0))
g = np.linspace(0, 6, 1201); v = np.concatenate([pure(x) for x in np.array_split(g, 24)])
mins = [i for i in range(1, len(g) - 1) if v[i] < v[i - 1] and v[i] < v[i + 1]]
ref = [minimize_scalar(lambda x: pure(x)[0], bounds=(g[i - 1], g[i + 1]), method="bounded", options=dict(xatol=1e-7)) for i in mins]
out = dict(pure_ratio_minima=[(float(z.x), float(z.fun)) for z in ref], at_zero=float(v[0]), at_6=float(v[-1]))
rows = []
for mu in (1e3, 1e4, 1e5, 1e6, 1e8, 1e10, 1e12, 1e14, 1e16):
    R = m.running(mu); ys = np.linspace(0.3, 1.5, 61) * R["yt"]; c = m.cost(mu, R, "t", yt=ys); i = int(np.argmin(c))
    lo, hi = ys[max(i - 1, 0)], ys[min(i + 1, 60)]; y = minimize_scalar(lambda t: m.cost(mu, R, "t", yt=t)[0], bounds=(lo, hi), method="bounded").x if 0 < i < 60 else ys[i]
    s = np.linspace(.1, .5, 81); w = s[np.argmin(np.concatenate([m.cost(mu, R, "l", sw2=x) for x in np.array_split(s, 3)]))]
    rows.append(dict(GeV=mu, SM_ratio=R["yt"]**2 / (4 * np.pi * R["as_"]), yt_SM=R["yt"], yt_cheapest_with_everything_else_SM=float(y), edge=not 0 < i < 60, sw2_SM=float(R["sw2"]), sw2_cheapest_leptons=float(w)))
out["scales"] = rows
json.dump(out, open("data/toe_pass13114_ratio.json", "w"), indent=1, default=float)
print({k: out[k] for k in out if k != "scales"}); [print({k: round(float(x), 4) for k, x in r.items()}) for r in rows]
