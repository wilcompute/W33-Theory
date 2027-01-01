"""Pass 13191 A+B: the full count, now with the height particles themselves, and with the free mass split by the heights.
 height particles: 3 labels x 27 complex spinless states at the point; mass^2 = g^2 |X|^2 CL (commutator law; for a once touched state this is the carrier mass), untouched ones a common mass m0; the real parts eaten by the height carriers are taken out.
 spin 1/2 of carrier type: E8 couples them to height and matter with the force strength, so the ones the heights touch get the mass of their carrier.  the untouched ones get nothing from the heights: only mu is free, or (loop) mu = k 3 g^2/(16 pi^2) / R.
 gravity: shift by operators h^2/M5^2 F^2: number only."""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import toe_pass13186_full as F
import toe_pass13189_label as B
import toe_pass13190_count as C
g2 = 4 * np.pi / 36; lg = C.lg
def count(t, x, M, h, mu, m0, loops=2, parts=False, heights=True):
    t = np.array(t); pr = F.ROOT @ t / 2 / np.pi; pr = abs(pr - np.round(pr)); un = pr < .008; f, r = B.index(un & B.HH); iR = M / pr[~un].min(); v = C.up(np.log(iR / 2 / np.pi))[loops - 1 if loops == 1 else 0]
    v = C.up(np.log(iR / 2 / np.pi))[0 if loops == 2 else 1].copy(); mv = np.sqrt(g2 / 2 * (C.TO @ np.array([1., 2 / 7]))) * h; D = {}
    D["matter"] = -(16 / 3 + 1 / 3) * sum((lg(F.W27 @ t / 2 / np.pi + y)[:, None] * f).sum(0) for y in (x, -x, 0.)); D["turned"] = -(8 / 3 - 7 / 2) * (lg(pr[~un])[:, None] * r[~un]).sum(0)
    k = un & ~B.HH; e = (lg(mv[k] / iR)[:, None] * r[k]).sum(0); D["height carriers"] = 7 / 2 * e; D["touched half"] = -8 / 3 * e; D["untouched half"] = -8 / 3 * lg(mu / iR) * r[un & B.HH].sum(0)
    if heights: ms = np.sqrt(g2 * 9 / 7 * B.CL) * h; ms = np.where(B.CL < 1e-9, m0, ms); D["height particles"] = -1 / 3 * (lg(np.minimum(ms / iR, .5))[:, :, None] * f[:, None, :]).sum((0, 1)) + 1 / 6 * e
    w = v + sum(D.values()) / 2 / np.pi; return (w, {k: (x / 2 / np.pi).tolist() for k, x in D.items()}, iR) if parts else w
def turn(f): m = g2 * 2 * np.pi * f ** 2 * 9 / 7 * .207 ** 2; b = C.OR.job((.4, (m,), 1))[0]["best"][0]; return dict(f=f, t=b["t"], forces=b["forces"], light=b["light"])
def neut(h, iR): MP = 2.435e18; return .0461 * (1.2e16 / h) ** 2 * 3.66023 * (MP ** 2 * iR / 2 / np.pi) ** (1 / 3) / MP
if __name__ == "__main__":
    fs = (.05, .07, .09, .11, .13, .15, .18, .22, .27, .33)
    with ProcessPoolExecutor(6) as ex: T = list(ex.map(turn, fs))
    print([(z["f"], z["forces"], z["light"]) for z in T]); R = []
    for z in T:
        if z["forces"] != 12: continue
        for M in np.logspace(16.3, 17.7, 15):
            h = z["f"] * M
            for a in (.1, .3, 1.):
                for s in ("free", "loop"):
                    for u in (np.logspace(-4, -.31, 16) if s == "free" else 3 * g2 / 16 / np.pi ** 2 * np.array([.33, 1, 3])):
                        w, D, iR = count(z["t"], .4, M, h, 1., a * h, 2, True); w = count(z["t"], .4, M, h, u * iR, a * h); R.append(dict(f=z["f"], M=M, h=h, m0=a, rule=s, u=float(u), mu=float(u * iR), miss=float(np.ptp(w)), inverse=w.tolist(), neutrino=float(neut(h, iR))))
    for s in ("free", "loop"):
        q = [r for r in R if r["rule"] == s]; print(s, "best", [(("%.2g" % r["M"]), "%.2g" % r["h"], r["m0"], "%.1g" % r["mu"], round(r["miss"], 2), round(r["neutrino"], 3)) for r in sorted(q, key=lambda r: r["miss"])[:4]])
        for a in (.1, .3, 1.): ok = [r for r in q if r["miss"] < .5 and r["m0"] == a]; nn = [r for r in ok if .025 < r["neutrino"] < .1]; print("  m0", a, "n", len(ok), "h", ok and ("%.1e %.1e" % (min(r["h"] for r in ok), max(r["h"] for r in ok))), "neutrino", ok and (round(min(r["neutrino"] for r in ok), 3), round(max(r["neutrino"] for r in ok), 3)), "both", len(nn), nn and ("M %.1e-%.1e mu %.0e-%.0e" % (min(r["M"] for r in nn), max(r["M"] for r in nn), min(r["mu"] for r in nn), max(r["mu"] for r in nn))))
    w, D, iR = count(T[3]["t"], .4, 1.5e17, .11 * 1.5e17, 1e15, .3 * .11 * 1.5e17, 2, True); [print("  ", k, np.round(v, 2)) for k, v in D.items()]; print(np.round(w, 1)); MP = 2.435e18; M5 = (MP ** 2 * iR / 2 / np.pi) ** (1 / 3); gr = 36 * (1.65e16 / M5) ** 2; print("gravity shift", gr, "1/R over M5", iR / M5)
    json.dump(dict(turns=T, rows=R, parts=D, gravity_shift=gr, circle_over_gravity=iR / M5), open("../data/toe_pass13191_full.json", "w"), indent=1)
