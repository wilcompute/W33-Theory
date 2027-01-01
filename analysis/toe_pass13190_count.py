"""Pass 13190 F: a full recount of the three strengths.  two things were missing or wrong in 13182 to 13189:
 (1) carriers that the turn leaves alone but the heights make heavy: mass g h / sqrt 2, far below the turned ones.  never counted.
 (2) spin 1/2 states of carrier type: a = 4 is one Dirac set, one loop number 4/3 a/4 = a/3 per root; 13189 used half of it.  check: a = 8 with 1 vector and 6 spinless must give zero (ten dimensional parent, -11/3 + 8/3 + 1).
 and (3) the same spin 1/2 states at phase 0 have no mass from the circle: free mass mu (a mass at the point is allowed, they are their own mirror).
 (4) the spinless copy of matter: 1/3 per index.
 state by state: every tower gives -b/(2 pi) ln(2 sin(pi p)), b as above, p = phase or mass x R."""
import json
import numpy as np
from scipy.optimize import minimize
import toe_pass13186_full as F
import toe_pass13186_shift as S
import toe_pass13189_label as B
from scipy.interpolate import CubicSpline
import toe_pass13190_strength as Z
import toe_pass13189_orbit as OR
G_ = np.linspace(np.log(1e14), np.log(1e18), 25); T_ = np.array([Z.up(x) for x in G_]); S_ = [CubicSpline(G_, T_[:, i]) for i in (0, 1)]
def up(L): return S_[0](L), S_[1](L)
lg = lambda p: -np.log(2 * np.sin(np.pi * np.clip(abs(p - np.round(p)), 1e-15, .5)))
AD = abs(F.ROOT @ F.W27[[F.I, F.Jx]].T) > 1e-9; K0 = 4 / 3
def touched(r): return np.array([any(np.allclose(F.W27[i] + s * r, w) for w in F.W27 for s in (1, -1)) for i in (F.I, F.Jx)], float)
TO = np.array([touched(r) for r in F.ROOT])                                # height 1, height 2 moved by this carrier?
def count(t, X, a, N, ns, M, h, mu, loops=1, parts=False):
    """t turn, X family phases, a carrier type spin states, N sets, ns spinless copies per label, M lightest turned carrier, h first height (second: sqrt(2/7)), mu mass of untouched spin 1/2 of carrier type"""
    t = np.array(t); pr = F.ROOT @ t / 2 / np.pi; pr = abs(pr - np.round(pr)); un = pr < .008; f, r = B.index(un & B.HH); iR = M / pr[~un].min(); v = up(np.log(iR / 2 / np.pi))[0 if loops == 2 else 1].copy(); g2 = 4 * np.pi / 36; mv = np.sqrt(g2 / 2 * (TO @ np.array([1., 2 / 7]))) * h; D = {}
    D["matter"] = -(4 / 3 * N + ns / 3) * sum((lg(F.W27 @ t / 2 / np.pi + x)[:, None] * f).sum(0) for x in X); D["turned carriers"] = -(a / 3 - 7 / 2) * (lg(pr[~un])[:, None] * r[~un]).sum(0)
    k = un & ~B.HH; D["height carriers"] = 7 / 2 * (lg(mv[k] / iR)[:, None] * r[k]).sum(0); D["untouched spin 1/2"] = -a / 3 * lg(mu / iR) * r[un].sum(0)
    w = v + sum(D.values()) / 2 / np.pi; return (w, {k: x / 2 / np.pi for k, x in D.items()}, v, int(6 + un.sum())) if parts else w
def oldjob(z):
    a, M, h, ls = z; O = []
    for l in ls:
        t = old(a, 4, 1, M, h, l); un = abs(np.exp(1j * F.ROOT @ t) - 1) < .05
        if (un & B.HH).sum() != 8 or un.sum() != 18: continue
        for L in (1, 2): w = count(t, [0.], a, 4, 1, M, h, 1e16, L); O.append(dict(a=a, M=M, h=h, l=float(l), loops=L, miss=float(np.ptp(w)), inverse=w.tolist()))
    return O
def old(a, N, ns, M, h, l):                                                # older world: E6 circle, turn with relaxed contact
    iR = 3 * M; m = 4 * np.pi / 36 * 2 * np.pi * h ** 2 * 9 / 7 / iR ** 2; e, sp = F.brane(m, l); return minimize(F.V, S.T0, args=(float(a), 4. * N, ns, e, sp), jac=True, method="BFGS", options=dict(gtol=1e-11)).x
def e8job(z):                                                              # one E8, family turn x: complete alignment test, then count
    x, M, h = z; iR = M / .207; m = 4 * np.pi / 36 * 2 * np.pi * h ** 2 * 9 / 7 / iR ** 2; b = OR.job((x, (m,), 1))[0]["best"][0]; O = []
    if b["forces"] != 12 or b["light"] != [0, 0, 9]: return [dict(x=x, M=M, h=h, cost=m, forces=b["forces"], light=b["light"])]
    for f in (.003, .01, .03, .1, .2, .35, .5):
        for L in (1, 2): w = count(b["t"], [x, -x, 0.], 8, 4, 1, M, h, f * iR, L); O.append(dict(x=x, M=M, h=h, cost=m, forces=12, mu=float(f * iR), loops=L, miss=float(np.ptp(w)), inverse=w.tolist()))
    O[0]["t"] = b["t"]; return O
if __name__ == "__main__":
    import sys
    from concurrent.futures import ProcessPoolExecutor
    w = sys.argv[1]
    with ProcessPoolExecutor(3) as ex:
        if w == "e8": O = sum(ex.map(e8job, [(x, M, h) for x in (.39, .405, .42) for M in (3e16, 6e16, 1e17, 2e17) for h in np.array([.05, .1, .15, .2, .3]) * M]), [])
        else: O = sum(ex.map(oldjob, [(a, M, h * M, (l,)) for a in (20, 24) for M in (3e16, 1e17, 3e17) for h in (.05, .12, .25) for l in np.linspace(.9, 2.4, 11)]), [])
    json.dump(O, open("../data/toe_pass13190_count_%s.json" % w, "w"), indent=1)
    for L in (1, 2): print(w, "loops", L, len(O)); [print({k: (float("%.3g" % v) if isinstance(v, float) else v) for k, v in r.items() if k not in ("t", "inverse", "cost")}, np.round(r["inverse"], 1)) for r in sorted([r for r in O if r.get("loops") == L], key=lambda r: r["miss"])[:6]]
