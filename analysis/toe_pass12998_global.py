"""Pass 12998, parts 3-5.  (a) wrapping numbers on CP2; (b) natural size of g_X; (c) fate of every flux."""
import json, math, os
import numpy as np, sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); out = {}
# (a) index on CP2 x S2 (c1 = 3h, spin^c charge 5/2 h + m u, SU(2) bundle with c1 = 0, c2 = k h u + l h^2).  h^3 = u^2 = 0, int h^2 u = 1
h, u, k, l, m, s = sp.symbols("h u k l m s")
def integ(e): return sp.expand(e).coeff(h, 2).coeff(u, 1)
def index(q):   # Dirac index with twist q h + m u and the SU(2) doublet: ch(E) = 2 - c2 + O(c2^2 = 0 in degree 6)
    X = q * h + m * u; c2 = k * h * u + l * h ** 2; A = 1 - 3 * h ** 2 / 24; ex = 1 + X + X ** 2 / 2 + X ** 3 / 6; return sp.expand(integ((2 - c2) * ex * A))
I = index(sp.Rational(5, 2)); out["index_doublet"] = str(I); print("(a) doublet index on CP2 x S2 =", I, "-> k must be even:", all(sp.Rational(I.subs({k: K, l: 0, m: 0})).is_integer == (K % 2 == 0) for K in range(-4, 5)))
# 4D theta coupling 5/2 per 2 pi: instanton-made axion strings wind by 4 pi, QCD coupling 5 per period -> integer; a singly wrapped string gives cos(theta), allowed
MP = 2.435e18; S = math.log(1.2e16 ** 4 / (1e-10 * .0755 ** 4)); fa = math.sqrt(1.5) * MP / S / 2.5; out["axion"] = dict(N_DW=5, fa_max=fa, m_neV=5.7e-6 * 1e12 / fa * 1e9); print("    N_DW = 5, f_a <", f"{fa:.2e}", "m_a >", round(out["axion"]["m_neV"], 3), "neV")
# (b) M^6 = 2 M_Pl^2/(pi^2 rho^4); flat background: g8^2 M^4 = 25/(6 (M rho)^2)
rows = []
for ir in (1.2e16, 6e16, 1.3e17, 3e17, 5.8e17):
    x = MP / ir; Mr = (math.sqrt(2) / math.pi * x) ** (1 / 3); g = 5 / (math.sqrt(6) * x); rows.append(dict(inv_rho=ir, M8=Mr * ir, M_rho=Mr, gX=g, gF=4 / x, g8hat=math.sqrt(25 / 6) / Mr, B=129.4 / g ** 2)); print("(b)", {a: f"{b:.3g}" for a, b in rows[-1].items()})
Mr = math.sqrt(25 / 6); x = Mr ** 3 * math.pi / math.sqrt(2); out["unit_coupling"] = dict(inv_rho=MP / x, gX=5 / (math.sqrt(6) * x), gF=4 / x); out["rows"] = rows; print("    8D coupling = 1 in 8D Planck units:", {a: f"{b:.3g}" for a, b in out["unit_coupling"].items()})
# (c) V = y^2 (1 - 2y + n^2 y^2/25); stationary points need n^2 <= 28.1
fate = {}
for n in (1, 3, 5, 7, 9, 11):
    nu = n * n / 25; d = 36 - 32 * nu
    if d < 0: fate[n] = dict(families=(n * n - 1) // 8, end="no vacuum: CP2 grows without limit"); continue
    y = (6 + math.sqrt(d)) / (8 * nu); V = y * y * (1 - 2 * y + nu * y * y); fate[n] = dict(families=(n * n - 1) // 8, V=V, end="flat, long-lived" if abs(V) < 1e-12 else "negative energy: collapse", collapse_time_sqrtk=None if abs(V) < 1e-12 else math.pi / math.sqrt(-V / 3))
out["fate"] = fate; [print("(c) flux", n, f) for n, f in fate.items()]; print("    eta at the top of the barrier:", -16 / 12., " large-size slope lambda:", 4 / math.sqrt(12))
# which other tuned Lambda would work: flux n0 flat -> largest allowed flux
out["other_tunings"] = {n0: max(n for n in range(1, 99, 2) if 8 * n * n <= 9 * n0 * n0) for n0 in range(3, 41, 2)}; first = [a for a, b in out["other_tunings"].items() if b > a]; print("    flat flux n0 is the largest allowed flux for all n0 below", min(first))
json.dump(out, open(os.path.join(ROOT, "data", "toe_pass12998_global.json"), "w"), indent=1, default=str)
