"""Pass 13075: (a) k^4 anisotropy of the K4-crystal acoustic branch; (b) radion potential of a 6D -> 4D
reduction on a Z6 orientifold of the hexagonal torus; (c) error budget of the one-photon K = 4P - 1 test."""
import itertools, json
import numpy as np
import sympy as sp

out = {}
# ---------- (a) anisotropy of theta(k) at order k^3 per pair of shifts ----------
V = np.array([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)], float)
arc = {}
for p in itertools.permutations(range(4)):
    if sum(1 for a in range(4) for b in range(a + 1, 4) if p[a] > p[b]) % 2 == 0:
        i, j, k, l = p
        arc[(l, k)] = (V[j] - V[i]) / 2


def theta(q):
    M = np.zeros((4, 4), complex)
    for (s, t), v in arc.items():
        M[t, s] += np.exp(1j * q @ v) / 3
    x = np.linalg.eigvalsh(M).max()
    return np.arccos(np.clip((3 * x * x - 1) / 2, -1, 1))


an = {}
for name, u in [("100", (1, 0, 0)), ("110", (1, 1, 0)), ("111", (1, 1, 1))]:
    u = np.array(u, float) / np.linalg.norm(u)
    ks = np.array([0.02, 0.04, 0.06, 0.08])
    th = np.array([theta(kk * u) for kk in ks])
    # fit theta/k = c0 (1 + c2 k^2)
    A = np.vstack([np.ones_like(ks), ks ** 2]).T
    c0, c2 = np.linalg.lstsq(A, th / ks, rcond=None)[0]
    an[name] = dict(c0=c0, c2_rel=c2 / c0)
    print("(a)", name, "theta/k = %.6f (1 %+.5f k^2)" % (c0, c2 / c0))
spread = max(v["c2_rel"] for v in an.values()) - min(v["c2_rel"] for v in an.values())
# GW170817: |dc/c| < ~1e-15 at f ~ 100 Hz; k a = 2 pi f a / c with a = lattice spacing
f, c = 100.0, 2.998e8
amax = np.sqrt(1e-15 / abs(spread)) * c / (2 * np.pi * f)
print("(a) k^2 anisotropy spread %.4f -> GW170817 allows a lattice spacing up to %.2e m" % (spread, amax))
out["anisotropy"] = dict(directions=an, spread=spread, max_spacing_m_GW170817=amax)

# ---------- (b) radion potential ----------
# 6D Einstein-Hilbert M^4 R; T2 of area ~ R^2; 4D Einstein frame (M_P fixed) multiplies the
# 6D energy density integrated over T2 by (M_P^2 / (M^4 R^2))^2  ->  V_E = rho_int / R^4 (units M = M_P = 1).
R, Lam, T, n = sp.symbols("R Lambda T n", positive=True)
rho_int = {"Lambda6": Lam * R ** 2,           # 6D vacuum energy x area
           "curvature": -4 * T,               # -(1/2) int R_2 = -2 pi chi (+ sum of positive brane tensions); T = pi chi/2 - sum(T_i)/4
           "flux": n ** 2 / R ** 2}           # (n / R^2)^2 x area
VE = sum(rho_int.values()) / R ** 4
print("(b) V_E =", sp.expand(VE))
x = sp.symbols("x", positive=True)  # x = 1/R^2
Vx = sp.expand(VE.subs(R, 1 / sp.sqrt(x)))
print("(b) in x = 1/R^2:", Vx)
a, b, cc = sp.symbols("a b c", positive=True)
gen = a * x - b * x ** 2 + cc * x ** 3
sols = sp.solve(sp.diff(gen, x), x)
xm = (b + sp.sqrt(b ** 2 - 3 * a * cc)) / (3 * cc)  # minimum branch (larger root)
assert any(sp.simplify(s - xm) == 0 for s in sols)
Vmin = sp.simplify(gen.subs(x, xm))
# window: minimum exists iff b^2 > 3ac ; V_min > 0 iff b^2 < 4ac
for ratio in [2.9, 3.2, 3.6, 3.99, 4.1]:
    av, cv = 1.0, 1.0
    bv = np.sqrt(ratio * av * cv)
    disc = bv ** 2 - 3 * av * cv
    if disc < 0:
        print("(b) b^2/ac = %.2f: no extremum" % ratio); continue
    xs = (bv + np.sqrt(disc)) / (3 * cv)
    Vv = av * xs - bv * xs ** 2 + cv * xs ** 3
    m2 = av * 0 - 2 * bv + 6 * cv * xs  # second derivative in x
    print("(b) b^2/ac = %.2f: x* = %.4f  V* = %+.5f  V'' = %+.4f  %s" % (ratio, xs, Vv, m2, "dS" if Vv > 0 and m2 > 0 else ("AdS" if m2 > 0 else "max")))
# Euler number of T2/Z6 from cone deficits at the fixed points of orders 6, 3, 2
deficit = sum(2 * sp.pi * (1 - sp.Rational(1, m)) for m in (6, 3, 2))
chi = sp.simplify(deficit / (2 * sp.pi))
print("(b) T2/Z6 cone deficits sum to", deficit, "-> chi =", chi, "(a sphere: positive curvature at the cone points)")
assert chi == 2
print("(b) mapping: a = Lambda6, b = curvature - brane tensions, c = n^2 -> window 3 a c < b^2 < 4 a c; known dS4 x S2 flux branch (Bousso-DeWolfe-Myers 2002)")
# Z6 freezes the shape: tau fixed by tau -> (tau-1)/tau type 60-degree rotation only at e^{i pi/3}
t = sp.symbols("t")
fixed = sp.solve(sp.Eq(t, (t - 1) / t), t)
print("(b) 60-degree rotation fixed tau:", fixed)
out["dS"] = dict(potential="V = Lambda6 x - 4T x^2 + n^2 x^3, x = 1/R^2",
                 window="3 a c < b^2 < 4 a c with a = Lambda6, b = 2 pi chi - sum T_i, c = n^2 (normalised units)",
                 shape_fixed=[str(s) for s in fixed],
                 caveats=["6D dilaton not stabilised", "Lambda6 > 0 needs a non-SUSY 6D vacuum",
                          "b comes from the sphere curvature of T2/Z6 (chi = 2), reduced by any positive brane tensions",
                          "the dS4 x S2 Einstein-Maxwell-Lambda branch is known (Bousso, DeWolfe, Myers, hep-th/0205080); only the hexagonal Z6 realisation is ours", "flux-changing and decay-to-nothing tunnelling not computed"])

# ---------- (c) photon test budget ----------
# measured <K> = 4 F - 1 with F the spin-orbit Bell fidelity; separable states have F <= 1/2 -> <K> <= 1
rows = []
for qplate in (0.99, 0.97, 0.95):
    for xtalk in (0.01, 0.03, 0.05):
        F = qplate * (1 - xtalk) + (1 - qplate) * 0.25  # imperfect conversion -> white-ish noise floor
        K = 4 * F - 1
        sd1 = 4 * np.sqrt(F * (1 - F))
        N5 = int(np.ceil((5 * sd1 / (K - 1)) ** 2))
        rows.append(dict(qplate=qplate, crosstalk=xtalk, F=round(F, 4), K=round(K, 3), photons_5sigma_vs_separable=N5))
        print("(c) q-plate %.2f crosstalk %.2f -> F %.3f <K> %.3f ; photons for 5 sigma above 1: %d" % (qplate, xtalk, F, K, N5))
out["photon_test"] = rows
json.dump(out, open("data/toe_pass13075_more.json", "w"), indent=1, default=float)

# ---------- (d) Newton constant with the speed conversion now fixed ----------
# translation lattice = displacements of closed walks of the K4 quotient (triangle periods generate)
tri = []
for cyc in itertools.permutations(range(4), 3):
    tri.append(sum(arc[(cyc[m], cyc[(m + 1) % 3])] for m in range(3)))
tri = np.array(tri)
best = None
for trip in itertools.combinations(range(len(tri)), 3):
    d = abs(np.linalg.det(tri[list(trip)]))
    if d > 1e-9 and (best is None or d < best):
        best = d
print("(d) smallest triangle-period cell volume:", round(best, 6), "(corpus: 32); per vertex", best / 4)
print("(d) far field G ~ (v/4pi)/r = %.6f / r ; corpus 2/pi = %.6f" % (best / 4 / (4 * np.pi), 2 / np.pi))
# c = a/(sqrt2 tau) from the acoustic speed 1/sqrt2 per shift; G_eff = a c^4/(6 pi E0) (corpus, conditional)
a_, tau, E0, hbar, G, cl = sp.symbols("a tau E0 hbar G c", positive=True)
Geff = a_ * (a_ / (sp.sqrt(2) * tau)) ** 4 / (6 * sp.pi * E0)
expr = Geff.subs(E0, hbar / tau).subs(a_, sp.sqrt(2) * cl * tau)
tau2 = sp.solve(sp.Eq(expr, G), tau)[0] ** 2
ratio = sp.simplify(tau2 / (hbar * G / cl ** 5))
print("(d) with E0 = hbar/tau: tau^2 =", ratio, "t_P^2 -> tau = %.4f t_P ; edge = 2 c tau = %.4f l_P" % (float(sp.sqrt(ratio)), 2 * float(sp.sqrt(ratio))))
out["newton"] = dict(cell_volume=best, tau_over_tP=float(sp.sqrt(ratio)), tau2_over_tP2=str(ratio),
                     conditions=["corpus identification u = extra count/72 (K = 48 E0)", "E0 = hbar/tau", "c = acoustic speed"])
json.dump(out, open("data/toe_pass13075_more.json", "w"), indent=1, default=float)
