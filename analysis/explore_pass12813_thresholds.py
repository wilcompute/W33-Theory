r"""Pass 12813b -- closing the string-unification gap with k_2 = k_3 = 1, k_Y = 4/3.

Fact used: in Z3 orbifolds there are no N=2 subsectors, so the moduli-dependent Dixon-Kaplunovsky-Louis threshold
vanishes identically.  The 0.98-decade gap between the alpha_2 = alpha_3 point and the Kaplunovsky scale
M_s = g * 5.27e17 GeV must then be closed by light charged states.  We scan vector-like additions (Dirac fermions or complex
scalars) in small Standard-Model representations, all at one mass M_X, and solve (one loop above M_Z, SM two-loop shift
ignored) for
   alpha_2^{-1}(M_s) = alpha_3^{-1}(M_s) = (3/4) alpha_Y^{-1}(M_s) = alpha_str^{-1},  M_s = 5.27e17 sqrt(4 pi alpha_str).
Unknowns: M_X and M_s (2), equations: 3 -> one prediction per representation set.  Report sets with a consistent solution.
"""
import itertools, json, os
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876
inv0 = np.array([127.951 * (1 - 0.23122), 127.951 * 0.23122, 1 / 0.1180])     # 1/alpha_Y, 1/alpha_2, 1/alpha_3 at MZ
bSM = np.array([41 / 6, -19 / 6, -7.0])                                         # SM normalisation of alpha_Y
# representation menu: (name, d3, d2, Y, T3(index of colour rep), T2)
T = {1: 0, 3: 0.5, 8: 3, 2: 0.5, 6: 2.5}
menu = [("Q'(3,2,1/6)", 3, 2, 1 / 6), ("D(3,1,-1/3)", 3, 1, -1 / 3), ("U(3,1,2/3)", 3, 1, 2 / 3), ("L'(1,2,-1/2)", 1, 2, -1 / 2),
        ("E(1,1,1)", 1, 1, 1.0), ("G(8,1,0)", 8, 1, 0.0), ("W(1,3,0)", 1, 3, 0.0), ("X(3,2,-5/6)", 3, 2, -5 / 6), ("S6(6,1,1/3)", 6, 1, 1 / 3),
        ("Tr(1,3,1)", 1, 3, 1.0)]
Tidx = {1: 0.0, 2: 0.5, 3: 0.5, 6: 2.5, 8: 3.0}
Tidx2 = {1: 0.0, 2: 0.5, 3: 2.0}


def db(rep, kind):
    name, d3, d2, Y = rep
    t3 = Tidx[d3] if d3 != 1 else 0.0; t2 = Tidx2[d2]
    f = 4 / 3 if kind == "dirac" else 1 / 3          # Dirac fermion (vector-like pair) or complex scalar
    return f * np.array([Y * Y * d3 * d2, t2 * d3, t3 * d2])


def solve(dB):
    def inv(t, tX):   # t = ln(mu/MZ)
        out = inv0 - bSM / (2 * np.pi) * t
        if t > tX: out = out - dB / (2 * np.pi) * (t - tX)
        return out
    sols = []
    for lx in np.linspace(np.log(1e3 / MZ), np.log(3e17 / MZ), 300):
        # find t where alpha_2 = alpha_3
        f = lambda t: inv(t, lx)[1] - inv(t, lx)[2]
        ts = np.linspace(1, np.log(1e19 / MZ), 200); v = [f(t) for t in ts]
        roots = [brentq(f, ts[i], ts[i + 1]) for i in range(len(ts) - 1) if v[i] * v[i + 1] < 0]
        for t in roots:
            I = inv(t, lx); a_str_inv = I[1]
            if a_str_inv <= 0: continue
            g = np.sqrt(4 * np.pi / a_str_inv)
            gapM = np.log10(MZ * np.exp(t)) - np.log10(5.27e17 * g)
            gapY = 0.75 * I[0] - a_str_inv
            sols.append((lx, t, gapM, gapY, a_str_inv))
    return sols


results = []
for kind in ("dirac", "scalar"):
    for r in range(1, 3):
        for combo in itertools.combinations(menu, r):
            for mult in itertools.product(range(1, 4), repeat=r):
                dB = sum(m * db(rep, kind) for m, rep in zip(mult, combo))
                sols = solve(dB)
                if not sols: continue
                arr = np.array(sols)
                if len(arr) < 2: continue
                # interpolate the M_X at which the scale gap vanishes, report the hypercharge residual there (the prediction)
                for i in range(len(arr) - 1):
                    a, b2 = arr[i], arr[i + 1]
                    if a[2] * b2[2] < 0 and abs(a[0] - b2[0]) < 0.2:
                        w = a[2] / (a[2] - b2[2]); x = a + w * (b2 - a)
                        results.append(dict(kind=kind, reps=[c[0] for c in combo], mult=list(mult), log10_MX=float(np.log10(MZ * np.exp(x[0]))),
                                            log10_Ms=float(np.log10(MZ * np.exp(x[1]))), gap_invalphaY=float(x[3]), inv_alpha_str=float(x[4]),
                                            kY_effective=float(4 / 3 * (x[3] + x[4]) / x[4] if False else (x[3] / 0.75 + x[4] / 0.75) / x[4] * 0.75 * 4 / 3 / 1.0)))
results.sort(key=lambda d: abs(d["gap_invalphaY"]))
print(len(results), "consistent sets; best:")
for d in results[:15]: print(d)
json.dump(dict(note="one-loop; Z3 has no N=2 sectors so no moduli threshold", solutions=results[:60]),
          open(os.path.join(ROOT, "data", "explore_pass12813_thresholds.json"), "w"), indent=1)
