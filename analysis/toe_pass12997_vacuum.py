"""Pass 12997, parts 3-5.  8D Einstein-Maxwell on CP2 (Ric = k g, M_Pl = 1 unless stated).
 (a) tuned flat background: scale relations; (b) axion window with the 8D extremality bound and the anomaly integer; (c) decay of flux 5 to lower flux through a 4-brane wrapped on a CP1; (d) gauge-Higgs singlets; (e) family gauge loops acting on the three points."""
import json, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, "analysis")); out = {}; MP = 2.435e18
# (a) k = 6/rho^2, CP1 area pi rho^2, V = pi^2 rho^4/2; flux g8 f pi rho^2 = 2 pi (5/2); k = f^2/M^6
cX = math.sqrt(6) / 5; rows = {f"{g}": cX * g * MP for g in (.01, .05, .1, .55)}; out["a"] = dict(inv_rho_over_gX_MPl=cX, inv_rho=rows, gF_over_gX=4 * cX, gX_for_1p2e16=1.2e16 / cX / MP, gX_for_6e16=6e16 / cX / MP); print("(a)", out["a"])
# Monte Carlo check of <K_a^2> = rho^2/8 for T = lambda_3/2
rg = np.random.default_rng(0); z = rg.normal(size=(200000, 3)) + 1j * rg.normal(size=(200000, 3)); p = abs(z) ** 2; p /= p.sum(1)[:, None]; print("    <K^2>/rho^2 =", round(float(np.mean((p[:, 0] + p[:, 1]) / 4 - (p[:, 0] - p[:, 1]) ** 2 / 4)), 4), "(1/8)")
# (b) f = 1/g_B, S = T pi rho^2, 8D extremality (4/3) T^2 <= g_B^2 M^6  ->  f S <= sqrt(3/2) M_Pl ; colour coupling N = 5/2 per 2 pi period
S0 = math.log((1.2e16) ** 4 / (1e-10 * .0755 ** 4)); ax = {}
for nm, mult in (("single wrapping allowed", 1), ("only even wrapping allowed", 2)): f = math.sqrt(1.5) * MP / (S0 / mult); fa = f / 2.5; ax[nm] = dict(f=f, fa=fa, m_neV=5.70e-6 * 1e12 / fa * 1e9, kHz=5.70e-6 * 1e12 / fa / 4.1357e-15 / 1e3)
out["b"] = ax; print("(b) S_min", round(S0, 1), ax)
# (c) V = k y^2 (1 - 2y + nu y^2), y = e^{-2s}, sigma = sqrt(12) s, nu = n^2/25.  V = 2 W'^2 - 3 W^2, H = W, sigma' = -2 W'.  Wall: T = 2 (W_in - W_out); T(s) = units * 0.876 y^2 for an extremal brane
q = math.sqrt(12)
def v(s, nu): y = np.exp(-2 * s); return y * y * (1 - 2 * y + nu * y * y)
T0 = math.sqrt(1.2) * 2 * math.pi * math.sqrt(6) * math.pi * 2 / (5 * math.pi ** 2) / math.sqrt(6); out["T0"] = T0
def solveW(nu, s0, W0, W2, s1, outw):
    eps = 1e-4 * (1 if s1 > s0 else -1); sg = None
    def f(s, W): r = v(s, nu) + 3 * W[0] ** 2; return [q * sgn * math.sqrt(max(r, 0) / 2)]
    sgn = np.sign(W2 * eps); return solve_ivp(f, (s0 + eps, s1), [W0 + .5 * W2 * (q * eps) ** 2], rtol=1e-9, atol=1e-13, dense_output=True, max_step=.01)
res = {}
for n in (3, 1):
    nu = n * n / 25; y = (6 + math.sqrt(36 - 32 * nu)) / (8 * nu); s0 = -.5 * math.log(y); W0 = math.sqrt(-v(s0, nu) / 3); h = 1e-4; m2 = (v(s0 + h, nu) + v(s0 - h, nu) - 2 * v(s0, nu)) / h ** 2 / 12; W2 = (6 * W0 - math.sqrt(36 * W0 ** 2 + 16 * m2)) / 8; m5 = math.sqrt(2 / 3)
    a = solveW(nu, s0, W0, W2, .6, 1); b = solveW(1., 0., 0., m5 / 2, s0, 0); c = solveW(1., 0., 0., m5 / 2, .6, 0); rows = []
    for s in np.linspace(s0 + .02, .58, 120):
        Wi = float(a.sol(s)[0]) if s <= a.t[-1] else np.nan; Wo = float((b if s < -1e-4 else c).sol(s)[0]) if abs(s) > 2e-4 else 0.; y_ = math.exp(-2 * s); rows.append((s, 2 * (Wi - Wo), T0 * y_ ** 2 * (5 - n) / 2))
    R = np.array(rows); ratio = R[:, 1] / R[:, 2]; j = np.nanargmax(ratio); res[n] = dict(s_min=s0, V_min=float(v(s0, nu)), best_s=float(R[j, 0]), critical_over_extremal=float(ratio[j]), at_s0=float(np.interp(0, R[:, 0], ratio))); print(f"(c) flux 5 -> {n}: AdS at s = {s0:.3f}, V = {v(s0,nu):.4g} k M_Pl^2; max critical/extremal tension = {ratio[j]:.4f} at s = {R[j,0]:.3f}; at s=0 {res[n]['at_s0']:.4f};", "samples", [(round(x[0], 2), round(x[1], 3), round(x[2], 3)) for x in rows[::20]])
out["c"] = res; print("    T0/(M_Pl^2 sqrt k) =", round(T0, 4))
# (e) gauge loops
G = []
for i, j in ((0, 1), (0, 2), (1, 2)): m = np.zeros((3, 3), complex); m[i, j] = m[j, i] = .5; G.append(m); m = np.zeros((3, 3), complex); m[i, j] = -.5j; m[j, i] = .5j; G.append(m)
G += [np.diag([.5, -.5, 0]).astype(complex), np.diag([1, 1, -2]) / (2 * math.sqrt(3)) + 0j]; G = np.array(G)
def P(w): t = np.einsum("i,aij,j->a", w.conj(), G, w).real; u = np.einsum("aij,j->ai", G, w); return (u.conj() @ u.T).real - np.outer(t, t)
def pts(x, turn): t1, t2, f = x; return [np.array([math.cos(t1), math.sin(t1), 0j]), np.array([1, 0, 0j]), np.array([math.cos(t2), math.sin(t2) * f * np.exp(1j * turn), math.sin(t2) * math.sqrt(1 - f * f)])]
def V(w, c=(1, 1, 1)): e = np.linalg.eigvalsh(sum(ci * P(wi) for ci, wi in zip(c, w))); e = e[e > 1e-12]; return float(np.sum(e ** 2)), float(np.sum(e ** 2 * np.log(e)))
X = json.load(open(os.path.join(ROOT, "data", "toe_pass12995_nufit7.json")))["12"]["x"][:3]; tu = np.radians(np.arange(0, 181, 15)); E = {}
for c in ((1, 1, 1), (1, 1, 2), (2, 2, 1), (1, 3, 1)): A = np.array([V(pts(X, t), c) for t in tu]); E[str(c)] = A.tolist(); print("(e) weights", c, "gauge loop energy vs turning angle: minimum at", np.degrees(tu[A[:, 1].argmin()]).round(), "maximum at", np.degrees(tu[A[:, 1].argmax()]).round(), "relative spread", (np.ptp(A[:, 1]) / abs(A[:, 1]).mean()).round(5), "| TrM^4 spread", np.ptp(A[:, 0]).round(8))
o = [np.eye(3, dtype=complex)[k] for k in range(3)]; print("    TrM^4, TrM^4 ln: orthogonal", np.round(V(o), 3), " fitted", np.round(V(pts(X, np.pi / 2)), 3), " coincident", np.round(V([o[0]] * 3), 3)); out["e"] = E
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12997_vacuum.json"), "w"), indent=1, default=float)
