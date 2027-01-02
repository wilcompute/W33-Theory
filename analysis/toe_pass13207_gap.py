"""Pass 13207 H: what closes the force gap?  13206 put all fermion superpartners at 2 TeV.  but if the forces are one at high energy, so are the masses of gluino, wino and bino, and at low energy they differ: M_i / alpha_i equal for all i (one loop, above m_s), and below m_s they run on.
 here: wino and higgsino at M_f, gluino at r M_f.  find the r that makes the gap zero, and the r that equal masses at the meeting point give."""
import json, math
import numpy as np
import toe_pass13206_twoloop as T
def up(ms, mf, r, tb=1.7):
    x = T.go(np.array([*T.G0, T.YT, .2582]), T.MT, mf, "sm", tb); keep = T.B1["split"], T.B2["split"]
    T.B1["split"] = (keep[0][0], keep[0][1], keep[0][2] - 2); T.B2["split"] = (keep[1][0], keep[1][1], (1.1, 4.5, -26))          # everything but the gluino
    try: x = T.go(x, mf, r * mf, "split", tb) if r > 1 else x
    finally: T.B1["split"], T.B2["split"] = keep
    return x, T.go(x, r * mf, ms, "split", tb)
def gap(ms, mf, r):
    keep = T.up; T.up = lambda a, b, c, l0=.2582: up(a, b, r)[1]
    try: return T.meet(ms, mf)
    finally: T.up = keep
def predicted(ms, mf):
    """M3/M2 at low energy for equal masses at the meeting point:  above m_s  M ~ g^2;  below, gaugino masses run with  16 pi^2 dlnM3/dlnE = -18 g3^2,  dlnM2 = -12 g2^2  (higgsino couplings left out)"""
    r = 3.
    for _ in range(20):
        x = T.up(ms, mf, 1.7); L = math.log(ms / mf); R = (x[2] / x[1]) ** 2; n = 200; y = x.copy(); h = -L / n; a = 0.
        for _ in range(n): a += h * (-18 * y[2] ** 2 + 12 * y[1] ** 2) / T.K; y = T.go(y, 1, math.exp(h), "split", 1.7, 1)
        r = R * math.exp(a)
        break
    return r
if __name__ == "__main__":
    o = []
    for ms in (1e5, 1e6, 1e7, 1e8):
        for mf in (1e3, 2e3, 5e3):
            lo, hi = 1., 40.; f = lambda r: gap(ms, mf, r)[2]
            if f(lo) * f(hi) > 0: print(ms, mf, "no zero", f(lo), f(hi)); continue
            for _ in range(12): m = math.sqrt(lo * hi); lo, hi = (m, hi) if f(m) < 0 else (lo, m)
            p = predicted(ms, mf); g = gap(ms, mf, p); o.append(dict(ms=ms, mf=mf, need=lo, predicted=p, gap_equal=f(1.), gap_predicted=g[2], meet=g[0])); print("m_s %.0e wino %.0e: gap %.3f with equal masses; zero at gluino/wino %.2f; unification predicts %.2f -> gap %.3f, meet %.2e" % (ms, mf, f(1.), lo, p, g[2], g[0]), flush=True)
    json.dump(o, open("../data/toe_pass13207_gap.json", "w"), indent=1)
