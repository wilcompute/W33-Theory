r"""Pass 12790 (extra): is the proton lifetime correlated with v_R across unknown GUT thresholds?  If so, Hyper-K (tau_p) predicts v_R,
and v_R ~ mu_0 is fixed independently by the top mass (FCC-ee): a two-experiment cross-check.  Two-loop SM to v_R, one-loop minimal
parity-symmetric LR above; generic thresholds delta_i ~ N(0, sigma) on 1/alpha_{B-L}, 1/alpha_L, 1/alpha_3 at M_U; for each draw solve exact
three-way unification for (v_R, M_U) and record tau_p.  Correlation of log tau_p with log v_R.
usage: py -3 analysis/explore_pass12790_correlation.py"""
import json, os, math
import numpy as np
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
MZ = 91.1876; aem_inv = 127.95; s2w = 0.23122; a3 = 0.1179
gg = lambda ainv: math.sqrt(4 * math.pi / ainv)
g0 = [gg((3 / 5) * aem_inv * (1 - s2w)), gg(aem_inv * s2w), gg(1 / a3), 0.9369]
b1 = np.array([41 / 10, -19 / 6, -7]); B2 = np.array([[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]]); cY = np.array([17 / 10, 3 / 2, 2])
def rhs(t, y):
    gs = y[:3]; yt = y[3]; k = 1 / (16 * math.pi ** 2)
    return np.concatenate([k * b1 * gs ** 3 + k * k * gs ** 3 * (B2 @ (gs ** 2) - cY * yt ** 2), [k * yt * (4.5 * yt ** 2 - 17 / 20 * gs[0] ** 2 - 9 / 4 * gs[1] ** 2 - 8 * gs[2] ** 2)]])
tgrid = np.linspace(math.log(1e8 / MZ), math.log(1e12 / MZ), 161)
sol = solve_ivp(rhs, [0, tgrid[-1]], g0, t_eval=tgrid, rtol=1e-10)
inv_at = np.array([[4 * math.pi / x ** 2 for x in sol.y[:3, k]] for k in range(len(tgrid))])     # (t, 3)
bLR = np.array([7.0, -7 / 3, -7 / 3, -7.0])
def solve(delta):
    best = None
    for k, t in enumerate(tgrid):
        i1, i2, i3 = inv_at[k]; inv = np.array([((5 / 3) * i1 - i2) / (2 / 3), i2, i2, i3]) + np.array([delta[0], delta[1], delta[1], delta[2]])
        dt = (inv[1] - inv[3]) / ((bLR[1] - bLR[3]) / (2 * math.pi))
        if dt <= 0: continue
        invU = inv - bLR / (2 * math.pi) * dt; mis = invU[0] - invU[1]
        if best is None or abs(mis) < abs(best[0]): best = (mis, MZ * math.exp(t), MZ * math.exp(t) * math.exp(dt), invU[1])
    mis, vR, MU, aUi = best
    return vR, MU, (MU ** 4) / ((1 / aUi) ** 2 * 0.938 ** 5) * 6.58e-25 / 3.15e7, mis
rng = np.random.default_rng(12790); out = {}
for sig in (0.5, 1.0):
    rows = [solve(rng.normal(0, sig, 3)) for _ in range(1500)]
    rows = [r for r in rows if abs(r[3]) < 0.05]
    lv = np.log10([r[0] for r in rows]); lt = np.log10([r[2] for r in rows])
    corr = float(np.corrcoef(lv, lt)[0, 1]); slope = float(np.polyfit(lt, lv, 1)[0])
    # v_R predicted from a measured tau_p = 1e34.5 yr
    sel = np.abs(lt - 34.5) < 0.15
    out[str(sig)] = dict(n=len(rows), corr_log_vR_log_tau=corr, slope_dlogvR_dlogtau=slope,
                         vR_range_if_tau_1e34p5=[float(10 ** np.percentile(lv[sel], 16)), float(10 ** np.percentile(lv[sel], 84))] if sel.sum() > 10 else None,
                         vR_range_all=[float(10 ** np.percentile(lv, 16)), float(10 ** np.percentile(lv, 84))])
    print(f"sigma={sig}: {len(rows)} solved; corr(log v_R, log tau_p) = {corr:+.2f}, d log v_R / d log tau = {slope:+.2f}; "
          f"v_R 68% range all {out[str(sig)]['vR_range_all'][0]:.1e}-{out[str(sig)]['vR_range_all'][1]:.1e}; given tau ~ 1e34.5: {out[str(sig)]['vR_range_if_tau_1e34p5']}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12790_correlation.json"), "w"), indent=1)
