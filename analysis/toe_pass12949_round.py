"""Pass 12949 (Claude track): harden or kill the finite-unification top closure of Pass 12948 (g_t^2 = (8/5) g^2 at M_X + tan beta = 1 SUSY at M_SS = mu0(M_t)).
 (1) SUSY-scale threshold: leading QCD gluino-stop matching |delta y_t/y_t| ~ g3^2/(12 pi^2) (1 - X_t) for degenerate masses (Bagnaschi-Giudice-Strumia-Villadoro
     1407.4081), plus MSbar -> DRbar (m_DR = m_MS (1 - alpha_s/(3 pi))): total |thr - 1| <= 2 g3^2/(12 pi^2) at M_SS; replaces Pass 12948's +-2%.
 (2) Gauge unification with MSSM only above M_SS: two-loop g1, g2, g3 from M_SS; M_23 where g2 = g3, alpha_1 mismatch there; FUT's own alpha_X = 0.0425 (hep-ph/9210218).
     Closure re-run with g = g2 = g3 at M_23.
 (3) Look-elsewhere over published gauge-Yukawa relations: finite SU(5) 8/5 (hep-ph/9210218), minimal-SU(5) reduction 2533/2605 and 89/65 (Kubo-Mondragon-Zoupanos,
     hep-ph/9903482), parallel Spin(8) 7/8; and over simple rationals p/q (q <= 10).
 (4) Bottom-tau: FUT g_b = g_tau at M_X (6/5 each). Ratio y_b/y_tau at M_X from low-energy values (y_b(M_t) 0.0156, y_tau(M_t) 0.0100), SM one-loop to M_SS,
     MSSM one-loop above (tan beta = 1: both scale by 1/cos beta, ratio unchanged); light-H_d overlap needed for the bottom.
 (5) Higgs-mass consistency: the closure is one relation among (M_t, M_h, alpha_s); dM_h/dM_t at fixed lambda-zero scale ~ 1.0/0.7 (Buttazzo Eq. 67 slopes).
usage: py -3 analysis/toe_pass12949_round.py   (~5 min)"""
import io, contextlib, json, math, os
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
run, mu0f = G3["G85"]["run"], G3["mu0"]
B_MS = np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]]); b_MS = np.array([33 / 5, 1, -3])
k = 1 / (16 * math.pi ** 2)
def rhs(t, v):
    g = np.array(v[:3]); y = v[3]; a = g ** 2
    dg = k * b_MS * g ** 3 + k * k * g ** 3 * (B_MS @ a) - k * k * g ** 3 * np.array([26 / 5, 6, 4]) * y * y
    g1s, g2s, g3s = a
    b1 = y * (6 * y * y - 16 / 3 * g3s - 3 * g2s - 13 / 15 * g1s)
    b2 = y * (-22 * y ** 4 + y * y * (16 * g3s + 6 * g2s + 6 / 5 * g1s) - 16 / 9 * g3s ** 2 + 8 * g3s * g2s + 136 / 45 * g3s * g1s + 15 / 2 * g2s ** 2 + g2s * g1s + 2743 / 450 * g1s ** 2)
    return list(dg) + [k * b1 + k * k * b2]
def start(Mt, a_s, thr):
    MSS = mu0f(Mt, a3=a_s); sol, Mt0 = run(Mt, a3=a_s)
    gY, g2, g3, yt, lam = sol.sol(math.log(MSS / Mt0))[:5]
    return MSS, [math.sqrt(5 / 3) * gY, g2, g3, yt * math.sqrt(2) * thr]
def ratio_at(Mt, MX, a_s=0.1180, thr=1.0, mode="g2"):
    MSS, v0 = start(Mt, a_s, thr)
    if mode == "unif23":
        s = solve_ivp(rhs, (math.log(MSS), math.log(1e19)), v0, rtol=1e-8, dense_output=True)
        ts = np.linspace(math.log(1e14), math.log(1e19), 3000); ys = s.sol(ts)
        i = int(np.argmin(np.abs(ys[1] - ys[2]))); return ys[3, i] / ys[1, i]
    s = solve_ivp(rhs, (math.log(MSS), math.log(MX)), v0, rtol=1e-8)
    g = s.y[:3, -1]; y = s.y[3, -1]
    return y / (g[1] if mode == "g2" else g[2])
def predict(c, MX=2e16, a_s=0.1180, thr=1.0, mode="g2"):
    try:
        return brentq(lambda m: ratio_at(m, MX, a_s, thr, mode) - c, 171.3, 176.0, xtol=1e-3)
    except ValueError:
        return None
cF = math.sqrt(8 / 5)

# ---- (1) thresholds
MSS0, v0 = start(172.71, 0.1180, 1.0)
g3s = v0[2] ** 2
d = g3s / (12 * math.pi ** 2)
thr_lo, thr_hi = 1 - 2 * d, 1 + 2 * d
p_lo, p_c, p_hi = predict(cF, thr=thr_hi), predict(cF), predict(cF, thr=thr_lo)
res["threshold"] = dict(g3sq_MSS=g3s, delta_each=d, thr_range=[thr_lo, thr_hi], Mt_range=[p_lo, p_hi], Mt_central=p_c)
print(f"(1) g3^2(M_SS) = {g3s:.3f}: each QCD threshold ~ {d * 100:.2f}%; |thr - 1| <= {2 * d * 100:.2f}% -> M_t = {p_c} (range {p_lo}-{p_hi})")

# ---- (2) unification
s = solve_ivp(rhs, (math.log(MSS0), math.log(1e19)), v0, rtol=1e-8, dense_output=True)
ts = np.linspace(math.log(1e13), math.log(1e19), 4000); ys = s.sol(ts)
a = 1 / (ys[:3] ** 2 / (4 * math.pi))
i23 = int(np.argmin(np.abs(a[1] - a[2]))); M23 = math.exp(ts[i23])
res["unification"] = dict(M23=M23, alpha_inv_at_M23=list(a[:, i23]), alpha1_mismatch=float(a[0, i23] - a[1, i23]),
                          alpha_X_FUT=0.0425, alpha_at_M23=float(1 / a[1, i23]))
pu = predict(cF, mode="unif23")
res["unification"]["Mt_pred_g_at_M23"] = pu
print(f"(2) g2 = g3 at M_23 = {M23:.1e}, alpha^-1 = ({a[0, i23]:.1f}, {a[1, i23]:.1f}, {a[2, i23]:.1f}): alpha_1 off by {a[0, i23] - a[1, i23]:+.1f}; "
      f"alpha(M_23) = {1 / a[1, i23]:.4f} vs FUT alpha_X 0.0425; closure with g = g2 = g3 at M_23: M_t = {pu:.2f}")

# ---- (3) look-elsewhere
rel = {"finite SU(5) 8/5": 8 / 5, "minimal SU(5) RoC 2533/2605": 2533 / 2605, "minimal SU(5) RoC 89/65": 89 / 65, "parallel Spin(8) 7/8": 7 / 8}
pub = {}
for kk, c2 in rel.items():
    m = predict(math.sqrt(c2))
    pub[kk] = dict(c=math.sqrt(c2), Mt_pred=m, pull=None if m is None else (m - 172.71) / math.sqrt(0.23 ** 2 + 0.2 ** 2))
    print(f"(3) {kk}: c = {math.sqrt(c2):.3f} -> M_t = {m if m is None else round(m, 2)}")
cwin = [ratio_at(172.71 - 0.3, 2e16), ratio_at(172.71 + 0.3, 2e16)]
rats = sorted({p / q for q in range(1, 11) for p in range(1, 31) if 0.5 <= p / q <= 4})
inwin = [r for r in rats if min(cwin) ** 2 <= r <= max(cwin) ** 2]
res["lookelsewhere"] = dict(published=pub, c_window=cwin, n_rationals=len(rats), rationals_in_window=inwin, frac=len(inwin) / len(rats))
print(f"(3) c^2 window for M_t 172.71 +- 0.3: {min(cwin) ** 2:.3f}-{max(cwin) ** 2:.3f}; simple rationals p/q (q<=10) in it: {[round(r, 3) for r in inwin]} of {len(rats)}")

# ---- (4) bottom-tau
sol, Mt0 = run(172.71, a3=0.1180)
def sm_ytb(t, v, gfun):
    yb, ytau = v; gY, g2, g3, yt = gfun(t)
    Y2 = 3 * yt ** 2 + 3 * yb ** 2 + ytau ** 2
    return [k * yb * (1.5 * (yb ** 2 - yt ** 2) + Y2 - 8 * g3 ** 2 - 9 / 4 * g2 ** 2 - 5 / 12 * gY ** 2),
            k * ytau * (1.5 * ytau ** 2 + Y2 - 9 / 4 * g2 ** 2 - 15 / 4 * gY ** 2)]
gfun = lambda t: sol.sol(t)[:4]
tS = math.log(MSS0 / Mt0)
s1 = solve_ivp(lambda t, v: sm_ytb(t, v, gfun), (0, tS), [0.0156, 0.0100], rtol=1e-8)
yb, ytau = s1.y[:, -1] * math.sqrt(2)
def mssm_bt(t, v):
    g1, g2, g3, yt, yb_, yta = v
    base = rhs(t, [g1, g2, g3, yt])
    return base + [k * yb_ * (6 * yb_ ** 2 + yt ** 2 + yta ** 2 - 16 / 3 * g3 ** 2 - 3 * g2 ** 2 - 7 / 15 * g1 ** 2),
                   k * yta * (4 * yta ** 2 + 3 * yb_ ** 2 - 3 * g2 ** 2 - 9 / 5 * g1 ** 2)]
s2 = solve_ivp(mssm_bt, (math.log(MSS0), math.log(2e16)), v0 + [yb, ytau], rtol=1e-8)
ybX, ytauX, ytX = s2.y[4, -1], s2.y[5, -1], s2.y[3, -1]
res["bottom_tau"] = dict(yb_over_ytau_MX=ybX / ytauX, overlap_needed=ybX / (math.sqrt(6 / 5) / math.sqrt(8 / 5) * ytX))
print(f"(4) y_b/y_tau at 2e16 = {ybX / ytauX:.2f} (FUT wants 1); light-H_d overlap needed for the bottom ~ {ybX / (math.sqrt(6 / 5) / math.sqrt(8 / 5) * ytX):.3f}")

# ---- (5) Higgs consistency
res["higgs"] = dict(dMh_dMt_fixed_scale=1.0 / 0.7, Mh_pred_at_measured_Mt=125.2 + (1.0 / 0.7) * (172.71 - p_c))
print(f"(5) closure as M_h(M_t): M_h = {125.2 + (1.0 / 0.7) * (172.71 - p_c):.2f} GeV at M_t 172.71 (slope {1.0 / 0.7:.2f})")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12949_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12949_round.json")
