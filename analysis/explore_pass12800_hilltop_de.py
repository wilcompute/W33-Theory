r"""Pass 12800 (new direction): CP-symmetric hilltop dark energy.
Dark energy as a pseudo-Goldstone field phi with V = Lambda^4 (1 + cos(phi/f)).  CP symmetry pins the vacuum angle theta = phi/f + pi to 0 or pi;
theta = pi (phi = 0) is the TOP of the potential -- a CP-symmetric universe placed there must eventually roll (dark energy is forced to evolve).
A small displacement phi_i = f * delta (e.g. inflationary fluctuation delta ~ H_inf/(2 pi f)) sets when it rolls.
Background: flat FRW, reduced Planck units M_p = 1, time in 1/H0; Omega_m = 0.31, Omega_r = 9.1e-5; Lambda^4 tuned so H(a=1) = H0.
Output: w(z) and a CPL fit w(a) = w0 + wa (1 - a) over z in [0, 2.3] weighted by the dark-energy density (the redshift range of DESI BAO),
compared with DESI DR2 + CMB + SNe (w0 ~ -0.75 +- 0.06, wa ~ -0.86 +- 0.23).
Also reports the mass m^2 = |V''| = Lambda^4/f^2 in units of H0 and log(M_p^4/Lambda^4), to compare with 2/alpha = 274.07.
usage: py -3 analysis/explore_pass12800_hilltop_de.py"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
Om, Orad = 0.31, 9.1e-5; rho_m0, rho_r0 = 3 * Om, 3 * Orad
def run(L4, f, delta, a0=1e-4):
    V = lambda p: L4 * (1 + np.cos(p / f)); dV = lambda p: -L4 / f * np.sin(p / f)
    def H2(N, p, pd):                                  # pd = dphi/dN ; rho_phi = H^2 pd^2/2 + V
        rb = rho_m0 * np.exp(-3 * N) + rho_r0 * np.exp(-4 * N) + V(p)
        return rb / (3 - 0.5 * pd ** 2)
    def rhs(N, y):
        p, pd = y; h2 = H2(N, p, pd)
        rho_tot = 3 * h2; P = rho_r0 * np.exp(-4 * N) / 3 + 0.5 * h2 * pd ** 2 - V(p)
        dlnH = -1.5 * (rho_tot + P) / rho_tot
        return [pd, -(3 + dlnH) * pd - dV(p) / h2]
    sol = solve_ivp(rhs, [np.log(a0), 0.0], [f * delta, 0.0], rtol=1e-9, atol=1e-12, dense_output=True)
    return sol, V, H2
def tuned(f, delta):
    def resid(lgL4):
        sol, V, H2 = run(10 ** lgL4, f, delta); p, pd = sol.y[:, -1]; return H2(0.0, p, pd) - 1.0
    lg = brentq(resid, -3, 2); return lg
def analyse(f, delta):
    lg = tuned(f, delta); L4 = 10 ** lg; sol, V, H2 = run(L4, f, delta)
    a = np.linspace(1 / 3.3, 1, 300); N = np.log(a); p, pd = sol.sol(N); h2 = H2(N, p, pd)
    K = 0.5 * h2 * pd ** 2; Vv = V(p); w = (K - Vv) / (K + Vv); rde = K + Vv
    W = rde / rde.max(); X = np.vstack([np.ones_like(a), 1 - a]).T
    c = np.linalg.lstsq(X * np.sqrt(W)[:, None], w * np.sqrt(W), rcond=None)[0]
    m_over_H0 = np.sqrt(L4) / f        # |V''|^(1/2) at the hilltop, H0 = 1
    return dict(f=f, delta=delta, log10_L4=lg, w_today=float(w[-1]), w0=float(c[0]), wa=float(c[1]), m_over_H0=float(m_over_H0), Omega_de=float(rde[-1] / 3))
rows = []
for f in (0.15, 0.2, 0.3, 0.5, 0.7, 1.0):
    for delta in (0.01, 0.05, 0.1, 0.3, 0.6, 1.0):
        try: rows.append(analyse(f, delta))
        except Exception as ex: rows.append(dict(f=f, delta=delta, error=str(ex)))
# DESI-like target
t_w0, s_w0, t_wa, s_wa, rho = -0.75, 0.06, -0.86, 0.23, -0.85      # approximate correlation between w0 and wa
for r in rows:
    if "w0" in r:
        dw0, dwa = (r["w0"] - t_w0) / s_w0, (r["wa"] - t_wa) / s_wa
        r["chi2_desi"] = float((dw0 ** 2 + dwa ** 2 - 2 * rho * dw0 * dwa) / (1 - rho ** 2))
# planck-unit scale: M_p (reduced) = 2.435e18 GeV, H0 = 67.4 km/s/Mpc = 1.438e-42 GeV
H0_over_Mp = 1.438e-42 / 2.435e18
for r in rows:
    if "log10_L4" in r: r["ln_Mp4_over_L4"] = float(-np.log(10 ** r["log10_L4"] * H0_over_Mp ** 2))   # L4 in M_p^2 H0^2 units -> M_p^4
out = dict(rows=rows, desi_target=dict(w0=t_w0, w0_err=s_w0, wa=t_wa, wa_err=s_wa), two_over_alpha=2 * 137.035999)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12800_hilltop_de.json"), "w"), indent=1)
print("   f   delta  w0      wa     w(z=0)  m/H0   chi2_DESI  ln(Mp^4/L^4)")
for r in rows:
    if "w0" in r: print("%5.2f %5.2f  %6.3f %6.3f  %6.3f  %5.2f  %7.2f   %.1f" % (r["f"], r["delta"], r["w0"], r["wa"], r["w_today"], r["m_over_H0"], r["chi2_desi"], r["ln_Mp4_over_L4"]))
    else: print(r)
print("2/alpha =", round(2 * 137.035999, 2))
