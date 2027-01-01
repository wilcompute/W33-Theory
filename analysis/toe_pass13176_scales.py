"""Pass 13176 D: numbers that can be tested.  Two routes.
 A) left-right step, no partners (13175), now SECOND order everywhere: M_R, M_U, strength -> proton lifetime (p -> e+ pi0) by E6 carriers of mass M_U, and neutrino mass m3 = m_b(high)^2 c / M_R (right-handed depths cancel).
 B) partners near some TeV, both heights near M_U: neutral pairs meet through two heights: M = h^2 / M_Pl(reduced).
 proton: 1/tau = (m_p pi/2)(alpha_U/M_U^2)^2 ... with A_R=2.7..3, matrix element .131 GeV^2 (lattice), V_ud: 2+.. standard formula for non-SUSY SO(10)/E6 (X and X' together: factor 5 -> with 1+(1+|Vud|^2)^2)."""
import json
import numpy as np
from scipy.optimize import fsolve
from toe_pass13170_strength import low, ai, da, MZ
from toe_pass13175_strength import sol
# --- second order coefficients from the list of particles: (kind, multiplicity, {group: dim rep}) ; U(1)_X charges X with GUT normalisation
Cas = {3: 4 / 3, 2: 3 / 4, 1: 0., 8: 3.}; Dyn = {3: .5, 2: .5, 1: 0.}
def coeff(fer, sca):                          # groups: colour 3, L 2, R 2, X
    b = np.array([-11., -22 / 3, -22 / 3, 0.]); B = np.diag([-102., -136 / 3, -136 / 3, 0.])
    for L, k1, k2 in ((fer, 2 / 3, 1), (sca, 1 / 3, 0)):
        for n, c, l, r, x in L:
            d = np.array([c, l, r, 1.]); tot = c * l * r; C = np.array([Cas[c], Cas[l], Cas[r], x * x]); S = np.array([Dyn[c] * l * r, Dyn[l] * c * r, Dyn[r] * c * l, x * x * tot]); G = np.array([3., 2., 2., 0.])
            b += n * k1 * S
            for i in range(4):
                for j in range(4): B[i, j] += n * S[i] * ((2 * C[j] if k2 else 4 * C[j]) + (i == j) * (10 / 3 * G[i] if k2 else 2 / 3 * G[i]))
    return b, B
f = np.sqrt(3 / 8)                             # X = sqrt(3/8)(B-L)
def content(nb, nr, nl): fer = [(3, 3, 2, 1, f / 3), (3, 3, 1, 2, -f / 3), (3, 1, 2, 1, -f), (3, 1, 1, 2, f)]; return coeff(fer, [(nb, 1, 2, 2, 0.), (nr, 1, 1, 2, f), (nl, 1, 2, 1, f)])
def up(a, b, B, t, n=60):
    h = t / n; g = lambda a: a * a / 2 / np.pi * (b + B @ a / 4 / np.pi)
    for _ in range(n): k = g(a); a = a + h * g(a + h * k / 2)
    return a
def route(c, a0=ai, order=2):
    """unknown: t_R, t_U, strength at the top; from the top down to M_R, then compare with the measured values carried up"""
    b, B = content(*c); B = B * (order == 2); s = sol(*c); x0 = [(s["log10_MR"] - np.log10(MZ)) * np.log(10), (s["log10_MU"] - s["log10_MR"]) * np.log(10), s["inverse"] / 10]
    def g(v): x = low(a0, v[0], 40); a = 1 / up(np.full(4, .1 / v[2]), b, B, -v[1], 30); return [a[0] - x[2], a[1] - x[1], .6 * a[2] + .4 * a[3] - x[0]]
    v, _, ok, _m = fsolve(g, x0, full_output=True); return (MZ * np.exp(v[0]), MZ * np.exp(v[0] + v[1]), .1 / v[2]) if ok == 1 and v[1] > 0 else None
def tau(M, aU, AR=2.9, W=.131, fam=1 + (1 + .9743 ** 2) ** 2):    # years
    mp, mpi, AL = .938, .135, 1.247; G = mp / 16 * np.pi * (1 - mpi ** 2 / mp ** 2) ** 2 * (4 * np.pi * aU) ** 2 / np.pi ** 2 / M ** 4 * (AR * AL) ** 2 / 2 * fam * W ** 2; return 6.582e-25 / G / 3.156e7
if __name__ == "__main__":
    mb = 1.0; rows = []; print("check SU(5) formula: tau(1e16, 1/40) = %.2g years" % tau(1e16, 1 / 40)); b, B = content(1, 1, 0); print("b", b)
    for c in [(a, r, l) for a in (1, 2, 3) for r, l in ((1, 0), (2, 0), (3, 0), (1, 1), (2, 2), (3, 3))]:
        o1, o2 = route(c, order=1), route(c)
        if o2 is None: rows.append(dict(content=c, none=True)); print(c, "no meeting"); continue
        MR, MU, aU = o2; rows.append(dict(content=c, MR=MR, MU=MU, inverse=1 / aU, MR1=o1[0] if o1 else None, MU1=o1[1] if o1 else None, tau=tau(MU, aU), m3_eV=mb ** 2 / MR * 1e9)); print(c, "first %.1e %.1e second %.1e %.1e 1/a %.1f tau %.1e m3 %.3f eV" % (*(o1[:2] if o1 else (0, 0)), MR, MU, 1 / aU, rows[-1]["tau"], rows[-1]["m3_eV"]))
    ok = [r for r in rows if "tau" in r and r["tau"] > 2.4e34]; print("survive 2.4e34 years:", [r["content"] for r in ok], "factor needed for the rest in M_U:", [round((2.4e34 / r["tau"]) ** .25, 2) for r in rows if "tau" in r and r["tau"] < 2.4e34])
    MPl = 2.435e18; B_ = [dict(h=h, M=h * h / MPl, m3_eV=mb ** 2 / (h * h / MPl) * 1e9, m3_depth=(174 * .053) ** 2 / (h * h / MPl) * 1e9) for h in (2e15, 5e15, 1e16, 2e16)]; [print("route B", x) for x in B_]
    json.dump(dict(A=rows, B=B_, limit=2.4e34), open("../data/toe_pass13176_scales.json", "w"), indent=1)
