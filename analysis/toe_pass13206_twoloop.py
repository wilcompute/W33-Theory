"""Pass 13206 H: the force check again, now with two loop running, and the Higgs mass at the same time.
 below M_f: known particles.  M_f to m_s: plus the fermion superpartners (split).  above m_s: everything.   at m_s the Higgs self coupling is fixed by the forces:  lambda = (g2^2 + .6 g1^2)/4 cos^2(2 beta)  (V = lambda/2 |H|^4, mass^2 = lambda v^2).
 for each m_s: gap = 1/alpha_3 - 1/alpha at the point where 1 and 2 meet, the meeting scale, and the tan(beta) that gives a Higgs of 125.1 GeV."""
import json, math
import numpy as np
PI = math.pi; K = 16 * PI ** 2; G0 = np.array([.4626, .6478, 1.1666]); MT = 172.6; YT = .9326; V = 246.22
B1 = dict(sm=(4.1, -19 / 6, -7), split=(4.5, -7 / 6, -5), susy=(6.6, 1, -3))
B2 = dict(sm=((3.98, 2.7, 8.8), (.9, 35 / 6, 12), (1.1, 4.5, -26)), split=((4.16, 3.6, 8.8), (1.2, 106 / 3, 12), (1.1, 4.5, 22)), susy=((7.96, 5.4, 17.6), (1.8, 25, 24), (2.2, 9, 14)))
CT = dict(sm=(1.7, 1.5, 2), split=(1.7, 1.5, 2), susy=(5.2, 6, 4))
def beta(x, w, tb):
    g, y, l = x[:3], x[3], x[4]; g2 = g ** 2; dg = g ** 3 / K * (np.array(B1[w]) + (np.array(B2[w]) @ g2 - np.array(CT[w]) * y * y) / K); a, b, c = g2
    if w == "susy": return np.array([*dg, y / K * (6 * y * y - 16 / 3 * c - 3 * b - 13 / 15 * a), 0.])
    dy = y / K * (4.5 * y * y - 8 * c - 2.25 * b - .85 * a + (-12 * y ** 4 + 36 * c * y * y - 108 * c * c) / K); L = l / 2; dl = 12 * l * l + l * (12 * y * y - 9 * b - 1.8 * a) - 12 * y ** 4 + 2.25 * b * b + .9 * a * b + .27 * a * a + 2 * (30 * y ** 6 - y ** 4 * (32 * c + 3 * L) + y * y * L * (80 * c - 144 * L) - 312 * L ** 3) / K
    if w == "split":
        s, k = math.sin(math.atan(tb)), math.cos(math.atan(tb)); u, d, p, q = math.sqrt(b) * s, math.sqrt(b) * k, math.sqrt(.6 * a) * s, math.sqrt(.6 * a) * k; S = 3 * u * u + 3 * d * d + p * p + q * q; dy += y / K * S / 2; dl += 2 * l * S - 5 * (u ** 4 + d ** 4) - 2 * (u * d) ** 2 - (p * p + q * q) ** 2 - 2 * (u * p + d * q) ** 2       # gaugino couplings at their tree values
    return np.array([*dg, dy, dl / K])
def go(x, a, b, w, tb, n=60):
    h = math.log(b / a) / n
    for _ in range(n): k1 = beta(x, w, tb); k2 = beta(x + h / 2 * k1, w, tb); k3 = beta(x + h / 2 * k2, w, tb); k4 = beta(x + h * k3, w, tb); x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return x
def up(ms, mf, tb, l0=.2582):
    x = go(np.array([*G0, YT, l0]), MT, mf, "sm", tb); return go(x, mf, ms, "split", tb) if ms > mf else x
def need(ms, mf, tb): x = up(ms, mf, tb); return x[4], (x[1] ** 2 + .6 * x[0] ** 2) / 4
def tanb(ms, mf):
    """measured Higgs run up to m_s, compared with what the forces demand"""
    f = lambda tb: (lambda a: a[0] - a[1] * math.cos(2 * math.atan(tb)) ** 2)(need(ms, mf, tb)); lo, hi = 1.0001, 50.
    if f(lo) * f(hi) > 0: return None
    for _ in range(40):
        m = math.sqrt(lo * hi); lo, hi = (m, hi) if f(m) * f(lo) > 0 else (lo, m)
    return lo
def meet(ms, mf, tb=2., mt=None):
    x = up(ms, mf, tb); x[3] = x[3] / math.sin(math.atan(tb)); t, s, old = math.log(ms), .05, None; f = lambda x: 4 * PI / x[:3] ** 2
    while f(x)[0] > f(x)[1]:
        if t > 46: return None
        x = go(x, 1, math.exp(s), "susy", tb, 2); t += s
    a = f(x); return math.exp(t), float(a[0]), float(a[2] - a[1])
if __name__ == "__main__":
    o = []
    for name, mfs in (("split", lambda m: 2e3), ("ordinary", lambda m: m)):
        for ms in (2e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9, 1e10):
            mf = min(mfs(ms), ms); tb = tanb(ms, mf); M, a, g = meet(ms, mf, tb or 2.); o.append(dict(kind=name, ms=ms, mf=mf, tanb=tb, meet=M, inv=a, gap=g)); print(name, "m_s %.0e tan beta %s meet %.2e 1/alpha %.2f gap %.3f" % (ms, tb and round(tb, 2), M, a, g))
    for d in (-1, 1): G0[2] += d * .004; print("g3 shift", d, "gap at 1e7: %.3f" % meet(1e7, 2e3)[2]); o.append(dict(kind="g3%+d" % d, gap=meet(1e7, 2e3)[2])); G0[2] -= d * .004
    json.dump(o, open("../data/toe_pass13206_twoloop.json", "w"), indent=1)
