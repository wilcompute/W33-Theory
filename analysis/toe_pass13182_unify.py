"""Pass 13182 D: do the three strengths meet when all scalar partners are as heavy as the heights?  One loop.  Light: the known particles, plus higgsino, wino, gluino at free masses.
 gluino lifetime: 4 s (m_scalar/1e9 GeV)^4 (1 TeV/m_gluino)^5 (known estimate); must be below 100 s."""
import itertools
import json
import numpy as np
from scipy.optimize import brentq
MZ = 91.19; A = np.array([59.01, 29.59, 8.44]); B = np.array([41 / 10, -19 / 6, -7]); D = dict(higgsino=np.array([2 / 5, 2 / 3, 0]), wino=np.array([0, 4 / 3, 0]), gluino=np.array([0, 0, 2.]))
def inv(L, M): return A - B / (2 * np.pi) * (L - np.log(MZ)) - sum(D[k] / (2 * np.pi) * max(0, L - np.log(m)) for k, m in M.items())
def meet(M, i=0, j=1):
    f = lambda L: (inv(L, M)[i] - inv(L, M)[j]); return brentq(f, np.log(1e6), np.log(1e22))
def gluino_for(mh, mw):                                                   # gluino mass that makes all three meet
    g = lambda l: (lambda L: inv(L, dict(higgsino=mh, wino=mw, gluino=10 ** l))[2] - inv(L, dict(higgsino=mh, wino=mw, gluino=10 ** l))[0])(meet(dict(higgsino=mh, wino=mw)))
    return 10 ** brentq(g, 1, 17) if g(1) * g(17) < 0 else None
if __name__ == "__main__":
    o = {}; L = meet({}); v = inv(L, {}); o["known particles only"] = dict(meet12=float(np.exp(L)), gap3=float(v[2] - v[0])); R = []
    for mh in (2e2, 1e3, 1e4, 1e5, 1e6, 1e8):
        for mw in (1e3, 1e4, 1e5, 1e6, 1e8):
            m = gluino_for(mh, mw)
            if m: U = np.exp(meet(dict(higgsino=mh, wino=mw))); life = 4 * (1.2e16 / 1e9) ** 4 * (1e3 / m) ** 5; R.append(dict(higgsino=mh, wino=mw, gluino=float(m), meet=float(U), inverse_strength=float(inv(np.log(U), dict(higgsino=mh, wino=mw, gluino=m))[0]), gluino_life_s=float(life)))
    o["solutions"] = R; o["gluino_needed_for_100s"] = float(1e3 * (4 * (1.2e7) ** 4 / 100) ** .2); ok = [r for r in R if r["gluino_life_s"] < 100 and r["meet"] > 1.2e16]; o["allowed"] = ok
    # (2) left and colour strengths alone; the right strength that the 1/5, 4/5 rule of SU(3)^3 then asks for
    L23 = brentq(lambda L: inv(L, {})[1] - inv(L, {})[2], 20, 60); v = inv(np.log(1.2e16), {}); o["left_colour_meet_GeV"] = float(np.exp(L23)); o["at_first_height"] = dict(left=float(v[1]), colour=float(v[2]), hypercharge=float(v[0]), right_needed=float((v[0] - v[1] / 5) / .8))
    # (3) heavy copies of ordinary matter with both handednesses (all pieces of a 27 and its mirror), one common mass: does any set of at most five make all three meet at or above 1.2e16?
    P = dict(Q=np.array([2 / 15, 2, 4 / 3]), D=np.array([4 / 15, 0, 2 / 3]), U=np.array([16 / 15, 0, 2 / 3]), L=np.array([2 / 5, 2 / 3, 0]), E=np.array([4 / 5, 0, 0])); S = []
    for n in itertools.product(range(4), range(4), range(4), range(4), range(4)):
        if not 0 < sum(n) < 6: continue
        d = sum(k * x for k, x in zip(n, P.values())); g = lambda U: A - B / 2 / np.pi * (U - np.log(MZ)); q = d / 2 / np.pi     # inverse strengths at U: g(U) - q * (U - lm)
        f = lambda U: (lambda y: (y[0] - y[1]) * (q[0] - q[2]) - (y[0] - y[2]) * (q[0] - q[1]))(g(U)); z = [(a, b) for a, b in zip(np.linspace(28, 42, 57)[:-1], np.linspace(28, 42, 57)[1:]) if f(a) * f(b) < 0]
        for a, b in z:
            U = brentq(f, a, b); k = 1 if abs(q[0] - q[1]) > abs(q[0] - q[2]) else 2; lr = (g(U)[0] - g(U)[k]) / (q[0] - q[k]) if q[0] != q[k] else -1; al = g(U)[0] - q[0] * lr
            if 0 < lr < U - np.log(1e3) and al > 1: S.append(dict(copies={c: k for c, k in zip(P, n) if k}, mass=float(np.exp(U - lr)), meet=float(np.exp(U)), inverse_strength=float(al)))
    o["copies_total"] = len(S); o["copies"] = sorted([r for r in S if 1.2e16 <= r["meet"] <= 2.2e17], key=lambda r: (sum(r["copies"].values()), r["meet"]))
    for r in o["copies"]: M, a4 = r["meet"], 4 * np.pi / r["inverse_strength"]; r["proton_years"] = float(6.582e-25 / (.938 / 32 / np.pi * .96 * (a4 / M ** 2) ** 2 * (2.5 * .103) ** 2 * 4.8) / 3.156e7)   # force carrier of mass M, usual matrix element .103 GeV^2, short-distance factor 2.5
    # (4) Higgs mass: known result for light higgsino, wino, gluino: partners must be lighter than 1e8 GeV (arXiv 1407.4081)
    o["higgs_mass_limit_on_partner_mass"] = 1e8
    print({k: x for k, x in o.items() if k not in ("solutions", "copies")}); print(len(o["copies"]), sum(r["proton_years"] > 2.4e34 for r in o["copies"])); [print(r["copies"], "%.1e %.1e %.1f %.0e" % (r["mass"], r["meet"], r["inverse_strength"], r["proton_years"])) for r in o["copies"][:14]]; json.dump(o, open("../data/toe_pass13182_unify.json", "w"), indent=1)
