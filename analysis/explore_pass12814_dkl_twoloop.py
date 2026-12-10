r"""Pass 12814b -- (i) moduli thresholds needed to close the string gap at k = (4/3, 1, 1); (ii) two-loop check of the light-state
solution; (iii) proton-decay bound on the D-quark couplings that the explicit model leaves unforbidden.

(i) 16 pi^2/g_a^2(mu) = k_a 16 pi^2/g_s^2 + b_a ln(M_s^2/mu^2) + Delta_a,  Delta_a = -b'_a log(|eta(T)|^4 Im T) + universal.
    For large Im T, -log(|eta|^4 Im T) -> (pi/3) Im T.  Solving the measured couplings at M_s (Kaplunovsky, self-consistent)
    gives the two universal-free combinations (b'_2 - b'_3) Im T and (b'_Y - (4/3) b'_2) Im T, hence their ratio, which any
    single-modulus Z6-II model must reproduce.
(ii) SM two loops plus extra one-loop beta shifts above M_X for 2 x (3,2)_{1/6} + 3 x (3,1)_{-1/3} Dirac fermions.
(iii) D-scalar exchange versus gauge-boson exchange: tau_D = tau_X (M_D/M_X)^4 (g^2/(lam1 lam2))^2.
"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; a_em = 1 / 127.951; s2 = 0.23122; a_s0 = 0.1180; yt0 = 0.99
a1 = 5 / 3 * a_em / (1 - s2); a2 = a_em / s2
b = np.array([41 / 10, -19 / 6, -7.0]); Bm = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12.0], [11 / 10, 9 / 2, -26.0]]); dY = np.array([17 / 10, 3 / 2, 2.0])
def run(extra_db_gut=np.zeros(3), tX=1e9):
    def rhs(t, y):
        a = y[:3]; yt = y[3]
        bb = b + (extra_db_gut if t > tX else 0)
        da = bb / (2 * np.pi) * a ** 2 + a ** 2 / (8 * np.pi ** 2) * (Bm @ a) - dY * a ** 2 * yt ** 2 / (32 * np.pi ** 3)
        g1s, g2s, g3s = 4 * np.pi * a
        return np.concatenate([da, [yt / (16 * np.pi ** 2) * (4.5 * yt ** 2 - 8 * g3s - 2.25 * g2s - 0.85 * g1s)]])
    return solve_ivp(rhs, [0, np.log(1e19 / MZ)], [a1, a2, a_s0, yt0], rtol=1e-10, atol=1e-13, dense_output=True, max_step=0.5)
inv = lambda s, t: np.array([5 / 3 / s.sol(t)[0], 1 / s.sol(t)[1], 1 / s.sol(t)[2]])
out = {}
# (i) self-consistent M_s: g from alpha_2(M_s) (level 1), M_s = 5.27e17 g
s = run()
f = lambda t: np.log(MZ * np.exp(t)) - np.log(5.27e17 * np.sqrt(4 * np.pi / inv(s, t)[1]))
tS = brentq(f, 30, 40); I = inv(s, tS)
# couplings at M_s must equal k_a/alpha_str + Delta_a/(4 pi): Delta_a = 4 pi (I_a - k_a/alpha_str); universal part drops in differences
d23 = 4 * np.pi * (I[1] - I[2]); dY2 = 4 * np.pi * (I[0] - 4 / 3 * I[1])
out["i_moduli"] = dict(log10_Ms=float(np.log10(MZ * np.exp(tS))), inv_alpha=[float(x) for x in I],
                       needed_b23_ImT=float(d23 / (np.pi / 3)), needed_bY2_ImT=float(dY2 / (np.pi / 3)), ratio=float(dY2 / d23),
                       note="(b'_2-b'_3) ImT and (b'_Y-(4/3)b'_2) ImT at large ImT; Delta_a = b'_a (pi/3) ImT")
print("(i)", out["i_moduli"])
# (ii) two-loop light-state solution (GUT-normalised alpha_1: db1 = (3/5) db_Y)
f43 = 4 / 3
def db_dirac(d3, d2, Y): 
    t3 = {1: 0, 3: 0.5}[d3]; t2 = {1: 0, 2: 0.5}[d2]
    return f43 * np.array([0.6 * Y * Y * d3 * d2, t2 * d3, t3 * d2])
dB = 2 * db_dirac(3, 2, 1 / 6) + 3 * db_dirac(3, 1, -1 / 3)
best = None
for lX in np.linspace(12, 16.5, 46):
    tX = np.log(10 ** lX / MZ); s = run(dB, tX)
    g23 = lambda t: inv(s, t)[1] - inv(s, t)[2]
    try: t23 = brentq(g23, 25, 42)
    except ValueError: continue
    I = inv(s, t23); gap = np.log10(MZ * np.exp(t23)) - np.log10(5.27e17 * np.sqrt(4 * np.pi / I[1]))
    if best is None or abs(gap) < abs(best[1]): best = (lX, gap, I[0] / I[1], np.log10(MZ * np.exp(t23)))
out["ii_two_loop_light_states"] = dict(log10_MX=best[0], scale_gap_dex=float(best[1]), kY_required=float(best[2]), log10_M23=float(best[3]))
print("(ii)", out["ii_two_loop_light_states"])
# (iii) proton decay through D (scalar) relative to the X-boson estimate of the paper (tau_X = 1.6e35 yr at 10^15.9, g^2 = 0.31)
tauX, MX, g2 = 1.6e35, 10 ** 15.9, 0.31
lim = 2.4e34
for lD in [best[0], 15.0, 15.9]:
    lam2_max = g2 * np.sqrt(tauX * (10 ** lD / MX) ** 4 / lim)
    out.setdefault("iii_proton", []).append(dict(log10_MD=float(lD), max_lam1_lam2=float(lam2_max)))
print("(iii)", out["iii_proton"])
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12814_dkl_twoloop.json"), "w"), indent=1)
