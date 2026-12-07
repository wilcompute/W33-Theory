r"""Pass 12800 (new direction, part 2): hilltop pseudo-Goldstone dark energy COUPLED to dark matter.
Coupled quintessence: nabla_mu T^{mu nu}_dm = -beta T_dm d^nu phi / M_p, so d rho_dm/dN = -3 rho_dm + beta rho_dm dphi/dN, and the field feels
V_eff' = V' + beta rho_dm.  An observer who assumes uncoupled dark matter (rho_m0 a^-3) infers rho_DE,eff = rho_tot - rho_m0,obs a^-3 - rho_r,
whose effective equation of state can cross -1 (phantom-like) even though the field itself never does.
Baryons (Omega_b = 0.049) uncoupled; total Omega_m,obs = 0.31 today.  CPL fit of w_eff over z in [0, 2.3] weighted by rho_DE,eff.
usage: py -3 analysis/explore_pass12800_coupled_hilltop.py"""
import json, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
Ob, Om_obs, Orad = 0.049, 0.31, 9.1e-5
def run(L4, f, delta, beta, rdm_i, a0=1e-3):
    V = lambda p: L4 * (1 + np.cos(p / f)); dV = lambda p: -L4 / f * np.sin(p / f)
    rb0, rr0 = 3 * Ob, 3 * Orad
    def parts(N, y):
        p, pd, lr = y; rdm = np.exp(lr)
        rb = rb0 * np.exp(-3 * N) + rr0 * np.exp(-4 * N) + rdm + V(p)
        h2 = rb / (3 - 0.5 * pd ** 2); return p, pd, rdm, h2
    def rhs(N, y):
        p, pd, rdm, h2 = parts(N, y)
        rho = 3 * h2; P = rr0 * np.exp(-4 * N) / 3 + 0.5 * h2 * pd ** 2 - V(p)
        dlnH = -1.5 * (rho + P) / rho
        return [pd, -(3 + dlnH) * pd - (dV(p) + beta * rdm) / h2, -3 + beta * pd]
    sol = solve_ivp(rhs, [np.log(a0), 0.0], [f * delta, 0.0, np.log(rdm_i)], rtol=1e-9, atol=1e-12, dense_output=True)
    return sol, parts, V
def tune(f, delta, beta):
    # fixed point for the initial dark-matter density (so that the observer's Omega_m = 0.31 today) nested with brentq on Lambda^4 (H = 1 today)
    a0 = 1e-3; target = 3 * (Om_obs - Ob)
    def solve_L4(lr):
        def resid(lg):
            sol, parts, V = run(10 ** lg, f, delta, beta, np.exp(lr), a0); return parts(0.0, sol.y[:, -1])[3] - 1.0
        return brentq(resid, -3, 2)
    lr = np.log(target) - 3 * np.log(a0)
    for _ in range(8):
        lg = solve_L4(lr); sol, parts, V = run(10 ** lg, f, delta, beta, np.exp(lr), a0)
        rdm_today = parts(0.0, sol.y[:, -1])[2]; lr += np.log(target / rdm_today)
        if abs(np.log(target / rdm_today)) < 1e-6: break
    return solve_L4(lr), lr
def analyse(f, delta, beta):
    lg, lr = tune(f, delta, beta); sol, parts, V = run(10 ** lg, f, delta, beta, np.exp(lr), 1e-3)
    a = np.linspace(1 / 3.3, 1, 300); N = np.log(a); y = sol.sol(N); p, pd, rdm, h2 = parts(N, y)
    rho_tot = 3 * h2; rde = rho_tot - 3 * Om_obs * a ** -3 - 3 * Orad * a ** -4
    w = -1 - np.gradient(np.log(np.abs(rde)), N) / 3
    W = np.abs(rde) / np.abs(rde).max(); X = np.vstack([np.ones_like(a), 1 - a]).T
    c = np.linalg.lstsq(X * np.sqrt(W)[:, None], w * np.sqrt(W), rcond=None)[0]
    return dict(f=f, delta=delta, beta=beta, w0=float(c[0]), wa=float(c[1]), w_today=float(w[-1]), w_min=float(w.min()), z_at_wmin=float(1 / a[np.argmin(w)] - 1))
t_w0, s_w0, t_wa, s_wa, rho = -0.75, 0.06, -0.86, 0.23, -0.85
rows = []
for f in (0.5, 0.7, 1.0):
    for delta in (0.3, 0.6, 1.0):
        for beta in (-0.1, -0.05, 0.0, 0.05, 0.1):
            try:
                r = analyse(f, delta, beta); dw0, dwa = (r["w0"] - t_w0) / s_w0, (r["wa"] - t_wa) / s_wa
                r["chi2_desi"] = float((dw0 ** 2 + dwa ** 2 - 2 * rho * dw0 * dwa) / (1 - rho ** 2)); rows.append(r)
            except Exception as ex:
                rows.append(dict(f=f, delta=delta, beta=beta, error=str(ex)[:60]))
json.dump(dict(rows=rows), open(os.path.join(ROOT, "data", "explore_pass12800_coupled_hilltop.json"), "w"), indent=1)
ok = [r for r in rows if "w0" in r]
for r in sorted(ok, key=lambda r: r["chi2_desi"])[:12]:
    print("f %.1f delta %.1f beta %+.1f  w0 %.3f wa %.3f  w(z=0) %.3f  w_min %.3f at z=%.2f  chi2 %.2f" % (r["f"], r["delta"], r["beta"], r["w0"], r["wa"], r["w_today"], r["w_min"], r["z_at_wmin"], r["chi2_desi"]))
print("failed:", sum("error" in r for r in rows), "of", len(rows))
