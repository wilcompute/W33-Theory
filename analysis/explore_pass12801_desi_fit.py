r"""Pass 12801 (5): CP-symmetric hilltop dark energy fitted to the DESI DR2 BAO distances themselves (not to a w0-wa summary).
Data: DESI DR2 Table IV (arXiv:2503.14738): BGS D_V/r_d; LRG1, LRG2, LRG3+ELG1, ELG2, QSO, Lya (D_M/r_d, D_H/r_d, r_MH).
Check: LCDM BAO-only best fit should reproduce the paper's Omega_m = 0.2975 +- 0.0086, h r_d = 101.54 +- 0.73 Mpc.
Models: LCDM; CPL w0wa (reference); hilltop pseudo-Goldstone V = Lambda^4 (1 + cos(phi/f)) started at phi_i = f delta, Lambda^4 tuned to flatness.
The overall scale h r_d is profiled analytically (D/r_d linear in 1/(h r_d)).  BAO alone; no CMB/SN (stated limitation).
usage: py -3 analysis/explore_pass12801_desi_fit.py"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp, cumulative_trapezoid
from scipy.optimize import brentq, minimize
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); C = 299792.458
rows = [("BGS", 0.295, 7.942, 0.075, None, None, None), ("LRG1", 0.510, 13.588, 0.167, 21.863, 0.425, -0.459), ("LRG2", 0.706, 17.351, 0.177, 19.455, 0.330, -0.404),
        ("LRG3+ELG1", 0.934, 21.576, 0.152, 17.641, 0.193, -0.416), ("ELG2", 1.321, 27.601, 0.318, 14.176, 0.221, -0.434), ("QSO", 1.484, 30.512, 0.760, 12.817, 0.516, -0.500),
        ("Lya", 2.330, 38.988, 0.531, 8.632, 0.101, -0.431)]
vec, cov_blocks, kinds = [], [], []
for nm, z, a, sa, b, sb, r in rows:
    if b is None: vec.append((z, "V", a)); cov_blocks.append(np.array([[sa ** 2]]))
    else: vec += [(z, "M", a), (z, "H", b)]; cov_blocks.append(np.array([[sa ** 2, r * sa * sb], [r * sa * sb, sb ** 2]]))
n = len(vec); Cinv = np.zeros((n, n)); i = 0
for blk in cov_blocks:
    k = blk.shape[0]; Cinv[i:i + k, i:i + k] = np.linalg.inv(blk); i += k
y = np.array([v[2] for v in vec])
def predict(Ez):                                     # Ez: callable E(z); returns dimensionless D/(c/H0) for each data point
    zg = np.linspace(0, 2.4, 2401); Eg = Ez(zg); chi = np.concatenate([[0], cumulative_trapezoid(1 / Eg, zg)])
    out = []
    for z, kind, _ in vec:
        DM = np.interp(z, zg, chi); DH = 1 / Ez(np.array([z]))[0]
        out.append(DM if kind == "M" else DH if kind == "H" else (z * DM ** 2 * DH) ** (1 / 3))
    return np.array(out)
def chi2_profile(Ez):
    t = predict(Ez); A = (t @ Cinv @ y) / (t @ Cinv @ t)      # A = c/(H0 r_d) -> h r_d = 2997.92458/A
    r = y - A * t; return float(r @ Cinv @ r), 2997.92458 / A
def E_lcdm(Om): return lambda z: np.sqrt(Om * (1 + z) ** 3 + (1 - Om))
def E_cpl(Om, w0, wa): return lambda z: np.sqrt(Om * (1 + z) ** 3 + (1 - Om) * (1 + z) ** (3 * (1 + w0 + wa)) * np.exp(-3 * wa * z / (1 + z)))
def E_hilltop(Om, f, delta):
    Orad = 9.1e-5; rm, rr = 3 * Om, 3 * Orad
    def run(L4):
        V = lambda p: L4 * (1 + np.cos(p / f)); dV = lambda p: -L4 / f * np.sin(p / f)
        def H2(N, p, pd): return (rm * np.exp(-3 * N) + rr * np.exp(-4 * N) + V(p)) / (3 - 0.5 * pd ** 2)
        def rhs(N, yv):
            p, pd = yv; h2 = H2(N, p, pd); rho = 3 * h2; P = rr * np.exp(-4 * N) / 3 + 0.5 * h2 * pd ** 2 - V(p)
            return [pd, -(3 - 1.5 * (rho + P) / rho) * pd - dV(p) / h2]
        s = solve_ivp(rhs, [np.log(1e-4), 0.0], [f * delta, 0.0], rtol=1e-8, atol=1e-11, dense_output=True); return s, H2
    lg = brentq(lambda x: (lambda s_H: s_H[1](0.0, *s_H[0].y[:, -1]) - 1.0)(run(10 ** x)), -3, 2)
    s, H2 = run(10 ** lg)
    def Ez(z):
        N = -np.log1p(np.asarray(z, float)); p, pd = s.sol(N); return np.sqrt(H2(N, p, pd))
    return Ez
res = {}
# LCDM
best = minimize(lambda x: chi2_profile(E_lcdm(x[0]))[0], [0.3], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-8))
c2, hrd = chi2_profile(E_lcdm(best.x[0])); res["LCDM"] = dict(Om=float(best.x[0]), h_rd=hrd, chi2=c2, dof=n - 2)
# CPL
bc = minimize(lambda x: chi2_profile(E_cpl(*x))[0] if -3 < x[1] < 0 and -4 < x[2] < 3 and 0.15 < x[0] < 0.5 else 1e9, [0.31, -0.8, -0.7], method="Nelder-Mead",
              options=dict(xatol=1e-5, fatol=1e-7, maxiter=4000))
c2, hrd = chi2_profile(E_cpl(*bc.x)); res["CPL"] = dict(Om=float(bc.x[0]), w0=float(bc.x[1]), wa=float(bc.x[2]), h_rd=hrd, chi2=c2, dof=n - 4)
# hilltop grid (profile Om)
grid = []
for f in (0.3, 0.5, 0.7, 1.0):
    for delta in (0.3, 0.6, 1.0, 1.4, 2.0):
        try:
            fit = minimize(lambda x: chi2_profile(E_hilltop(x[0], f, delta))[0] if 0.15 < x[0] < 0.5 else 1e9, [0.30], method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-5))
            c2, hrd = chi2_profile(E_hilltop(fit.x[0], f, delta)); grid.append(dict(f=f, delta=delta, Om=float(fit.x[0]), h_rd=hrd, chi2=c2))
        except Exception as ex: grid.append(dict(f=f, delta=delta, error=str(ex)[:50]))
ok = [g for g in grid if "chi2" in g]; bh = min(ok, key=lambda g: g["chi2"]); res["hilltop_best"] = bh; res["hilltop_grid"] = grid
json.dump(dict(data=[list(r) for r in rows], results=res), open(os.path.join(ROOT, "data", "explore_pass12801_desi_fit.json"), "w"), indent=1)
print("LCDM : Om %.4f  h r_d %.2f  chi2 %.2f / %d   (paper: 0.2975, 101.54)" % (res["LCDM"]["Om"], res["LCDM"]["h_rd"], res["LCDM"]["chi2"], res["LCDM"]["dof"]))
print("CPL  : Om %.3f w0 %.3f wa %.3f  chi2 %.2f  (Delta chi2 vs LCDM %.2f for 2 extra params)" % (res["CPL"]["Om"], res["CPL"]["w0"], res["CPL"]["wa"], res["CPL"]["chi2"], res["CPL"]["chi2"] - res["LCDM"]["chi2"]))
for g in sorted(ok, key=lambda g: g["chi2"])[:8]: print("hilltop f %.1f delta %.1f  Om %.3f  h r_d %.2f  chi2 %.2f  (Delta vs LCDM %.2f)" % (g["f"], g["delta"], g["Om"], g["h_rd"], g["chi2"], g["chi2"] - res["LCDM"]["chi2"]))
print("failed:", sum("error" in g for g in grid))
