"""Pass 12811 -- TOE-first test: integer link spins as Kac-Moody levels (heterotic string unification).

Dictionary.  A spin-S quantum link keeps the electric flux |E| <= S.  SU(2)_k WZW keeps integrable spins j <= k/2, so a
spin-S link is the top integrable representation at level k = 2S, and the truncation law alpha = 1/(2 pi S) reads
alpha^{-1} = pi k: the inverse coupling is proportional to the level.  The same relation holds tree-level in the
heterotic string: k_a alpha_a(M_s) = alpha_str for every gauge factor, with integer levels for non-abelian factors.  The
string scale is fixed by the coupling (Kaplunovsky, MS-bar): M_s = g_str * 5.27e17 GeV.

Test.  Run the SM couplings at two loops.  For integer levels (k2, k3) find the scale where
alpha_3^{-1}/alpha_2^{-1} = k3/k2, then read off alpha_str = k2 alpha_2 and the hypercharge level k_Y = alpha_str/alpha_Y
(standard SU(5) value 5/3).  The test is self-consistent if this scale equals M_s(g_str).  Also report the light
threshold that would be needed to close any mismatch in M (log10 M_cross - log10 M_s), and compare k_Y with simple rationals.
"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; a_em = 1 / 127.951; s2 = 0.23122; a_s0 = 0.1180; yt0 = 0.99
a1 = 5 / 3 * a_em / (1 - s2); a2 = a_em / s2
b = np.array([41 / 10, -19 / 6, -7.0]); B = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12.0], [11 / 10, 9 / 2, -26.0]]); dY = np.array([17 / 10, 3 / 2, 2.0])


def rhs(t, y):
    a = y[:3]; yt = y[3]
    da = b / (2 * np.pi) * a ** 2 + a ** 2 / (8 * np.pi ** 2) * (B @ a) - dY * a ** 2 * yt ** 2 / (32 * np.pi ** 3)
    g1s, g2s, g3s = 4 * np.pi * a
    dyt = yt / (16 * np.pi ** 2) * (4.5 * yt ** 2 - 8 * g3s - 2.25 * g2s - 0.85 * g1s)
    return np.concatenate([da, [dyt]])


sol = solve_ivp(rhs, [0, np.log(1e19 / MZ)], [a1, a2, a_s0, yt0], rtol=1e-10, atol=1e-13, dense_output=True)
inv = lambda t: (5 / 3 / sol.sol(t)[0], 1 / sol.sol(t)[1], 1 / sol.sol(t)[2])   # (1/alpha_Y, 1/alpha_2, 1/alpha_3)
lg = lambda t: np.log10(MZ * np.exp(t))
MK = 5.27e17

rows = []
for k2 in range(1, 31):
    for k3 in range(1, 31):
        r = k3 / k2
        f = lambda t: inv(t)[2] / inv(t)[1] - r
        ts = np.linspace(np.log(1e3 / MZ), np.log(1e19 / MZ), 400); v = [f(t) for t in ts]
        for i in range(len(ts) - 1):
            if v[i] * v[i + 1] < 0:
                t = brentq(f, ts[i], ts[i + 1]); iY, i2, i3 = inv(t)
                a_str = k2 / i2; g = np.sqrt(4 * np.pi * a_str)
                rows.append(dict(k2=k2, k3=k3, log10_M=lg(t), inv_a2=i2, inv_a3=i3, inv_aY=iY, alpha_str_inv=1 / a_str,
                                 g_str=g, log10_MK=np.log10(MK * g), mismatch_dex=lg(t) - np.log10(MK * g), kY=a_str * iY))
# the k2 = k3 family is the physically natural one (equal non-abelian levels)
eq = [r for r in rows if r["k2"] == r["k3"]]
best = sorted(rows, key=lambda r: abs(r["mismatch_dex"]))[:12]


def nice(x, qmax=12):
    from fractions import Fraction
    fr = Fraction(x).limit_denominator(qmax); return f"{fr.numerator}/{fr.denominator}", abs(float(fr) - x)


out = dict(note=__doc__.strip().splitlines()[0], equal_levels=eq[:1], best_selfconsistent=best)
print("k2 = k3 (alpha_2 = alpha_3 crossing, independent of the common level):")
r = eq[0]; print("  M = 10^%.3f GeV, 1/alpha_2 = 1/alpha_3 = %.2f, 1/alpha_Y = %.2f, ratio aY^-1/a2^-1 = %.4f" % (r["log10_M"], r["inv_a2"], r["inv_aY"], r["inv_aY"] / r["inv_a2"]))
for k in [1, 2, 3]:
    a_str_inv = r["inv_a2"] / k; g = np.sqrt(4 * np.pi / a_str_inv)
    print("  level k=%d: 1/alpha_str = %.2f, g = %.3f, Kaplunovsky M_s = 10^%.3f, mismatch %.2f dex, k_Y = %.4f (%s)" % (
        k, a_str_inv, g, np.log10(MK * g), r["log10_M"] - np.log10(MK * g), k * r["inv_aY"] / r["inv_a2"], nice(k * r["inv_aY"] / r["inv_a2"])[0]))
print("best self-consistent integer (k2,k3):")
for r in best: print("  k2=%2d k3=%2d  M=10^%.2f  M_s=10^%.2f  mismatch %+.3f dex  k_Y=%.3f" % (r["k2"], r["k3"], r["log10_M"], r["log10_MK"], r["mismatch_dex"], r["kY"]))

# link dictionary at the alpha_2 = alpha_3 point: implied levels if alpha^{-1} = pi k for U(1) with q0 = 1/2 (alpha_Y^{-1} = pi k q0^2 *2)
r = eq[0]
out["link_dictionary"] = dict(S_Y_q0half=r["inv_aY"] / (2 * np.pi * 0.25), S_Y_q0one=r["inv_aY"] / (2 * np.pi), k_Y_over_k2=r["inv_aY"] / r["inv_a2"])
print("at alpha_2=alpha_3: spin of a q0=1/2 hypercharge link = %.2f, q0=1 link = %.2f" % (out["link_dictionary"]["S_Y_q0half"], out["link_dictionary"]["S_Y_q0one"]))
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12811_kacmoody.json"), "w"), indent=1, default=float)
