"""Pass 13205 H: forces and proton together.  split pattern: fermion partners (gauginos, higgsinos) at m_f, scalar partners at m_s.
 forces: one loop, two loop shift as in toe_pass13205_forces.py (only approximate for split).  gap = mismatch of 1/alpha_3 where 1 and 2 meet.
 proton: C6 = C5 y_t y_tau V_ts R2 m_f/(16 pi^2 m_s^2) with C5 = R y_t y_b / M, R = median of the computed strength at the two knob point;  p -> K nu as in toe_pass13204_rate.py."""
import json, math, sys
import toe_pass13205_forces as F
PI = F.PI; SPL = (4.5, -7 / 6, -5)
def gap(mf, ms, two=True):
    def inv(i, M):
        x = F.A[i]; last = F.MZ
        for m, b in ((mf, F.SM), (ms, SPL), (1e99, F.SU)):
            hi = min(M, m)
            if hi > last: x -= b[i] / PI * math.log(hi / last); last = hi
        return x - (F.TWO[i] * math.log(M / F.MZ) / math.log(2e16 / F.MZ) if two else 0)
    a, b = 1e10, 1e19
    for _ in range(200): m = math.sqrt(a * b); a, b = (m, b) if inv(0, m) > inv(1, m) else (a, m)
    return a, inv(2, a) - inv(0, a), inv(0, a)
def life(R, mf, ms, tb=2., M=2e16, yt=.5, Vts=.04, R2=2.):
    cb = 1 / math.sqrt(1 + tb * tb); yb, ytau = .006 / cb, .01 / cb; C5 = R * yt * yb / M; L = mf / ms ** 2 * (1 if ms <= mf * 1.01 else (math.log(ms ** 2 / mf ** 2) - 1 if ms > 3 * mf else 1)); C6 = C5 * yt * ytau * Vts * R2 * L / (16 * math.pi ** 2); G = .9383 * (1 - (.4937 / .9383) ** 2) ** 2 * (.0144 * C6) ** 2 / (32 * math.pi * .1305 ** 2); return 6.582e-25 / G / 3.156e7
if __name__ == "__main__":
    R = float(sys.argv[1]); o = []
    for mf in (2e3, 1e4):
        for ms in (mf, 1e5, 1e6, 1e7, 1e8, 1e9):
            M, g, i = gap(mf, ms); t = life(R, mf, ms); o.append(dict(mf=mf, ms=ms, gap=g, meet=M, years=t)); print("fermions %.0e scalars %.0e" % (mf, ms), "gap %.2f" % g, "meet %.1e" % M, "proton %.1e years" % t, "ok" if t > 5.9e33 else "excluded")
    json.dump(dict(R=R, rows=o), open("../data/toe_pass13205_split.json", "w"), indent=1)
