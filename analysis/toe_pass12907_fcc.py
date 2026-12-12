"""Pass 12907 (Claude track): FCC-hh discrimination between the hybrid and B', recomputed.
 Pass 12716 (explore_pass12716_round.py section 4) gave Bayes factors ~45 at M_VL = 3 TeV with M_t = 172.57 and the then-current prior odds
 (hybrid 0.75, B' 0.044). Here the same RGE machinery (Pass 12703: two-loop SM running + vectorlike top partner) with:
   * M_t = 172.80 (toponium-corrected, Pass 12719), M_h = 125.20, alpha_s = 0.1180;
   * hybrid: matching at M_SS = sqrt(M_VL M_GUT / c), c log-uniform [0.3, 3] (pseudo-Goldstone relation, Pass 12714); B': dark-dimension
     matching M5(R), R log-uniform [0.0088, 0.2] um, with the mesogenesis mediator Y (as in 12716);
   * measurement errors sigma(y') = 0.017 (the FCC-hh estimate on the status page) and 0.005 (optimistic), plus 0.0036 theory;
   * M_VL = 2.2 TeV (inside the FCC-hh precision window) and 3 TeV;
   * prior odds from the current ledger (W = 15 GeV): hybrid 0.0027-0.0041 (Pass 12906), B' 0.055, generic VLQ 1.
 Output: Bayes factor hybrid/B' for each truth, and posterior odds.
usage: py -3 analysis/toe_pass12907_fcc.py   (~2 min)"""
import json, math, os, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); T0 = time.time(); res = {}
K = 1 / (16 * math.pi ** 2); aG = 4.1e16
src03 = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read()
G = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
exec(src03.split("# ======================================================================= (4)")[0], G)
initial, beta_sm, beta_vl, OFF3, M5f = (G[k] for k in ("initial", "beta_sm", "beta_vl", "OFF3", "M5"))
dl_ = lambda y: (5 / 6) * 3 * K * y[5] ** 4 - 2 * y[4] * 3 * K * y[5] ** 2 / 3
MT = 172.80


def lam_end(yp, tgt, mvl, withY=False, Mt=MT):
    Mt0 = Mt - OFF3; kw = dict(rtol=1e-8, atol=1e-11, max_step=0.5)
    y = solve_ivp(lambda t, y: beta_sm(*y[:5]) + [0.0], (0, math.log(mvl / Mt0)), np.array(initial(Mt, 125.20, 0.1180) + [yp]), **kw).y[:, -1].copy()
    y[4] += dl_(y)
    def rhs(t, y):
        d = list(beta_vl(*y))
        if withY and Mt0 * math.exp(t) > max(mvl, 2000.0): d[2] += K * y[2] ** 3 / 6; d[0] += K * y[0] ** 3 / 9
        return d
    return solve_ivp(rhs, (math.log(mvl / Mt0), math.log(tgt / Mt0)), y, **kw).y[:, -1][4]


ypt = lambda tgt, mvl, **kw: brentq(lambda p: lam_end(p, tgt, mvl, **kw), 0.2, 1.0, xtol=1e-5)
# control: Pass 12716's value at M_t = 172.57
yc = ypt(math.sqrt(3000.0 * aG / 1.0), 3000.0, Mt=172.57)
print(f"control (M_t = 172.57, M_VL = 3 TeV, c = 1): hybrid y' = {yc:.4f}")
prior = {"hybrid": (0.0027, 0.0041), "B'": 0.055}
rows = []
for mvl in (2200.0, 3000.0):
    cs = np.exp(np.linspace(math.log(0.3), math.log(3), 7)); Rs = np.exp(np.linspace(math.log(0.0088), math.log(0.2), 7))
    yH = np.array([ypt(math.sqrt(mvl * aG / c), mvl) for c in cs]); yB = np.array([ypt(M5f(R * 1e-6), mvl, withY=True) for R in Rs])
    print(f"M_VL = {mvl / 1e3:.1f} TeV: hybrid y' {yH.min():.4f}-{yH.max():.4f}; B' y' {yB.min():.4f}-{yB.max():.4f}  ({time.time() - T0:.0f} s)")
    for truth in ("hybrid", "B'"):
        yobs = float(np.median(yH if truth == "hybrid" else yB))
        for sm in (0.017, 0.005):
            st = math.hypot(sm, 0.0036)
            LH = float(np.mean(norm.pdf(yobs, yH, st))); LB = float(np.mean(norm.pdf(yobs, yB, st)))
            BF = LH / LB
            post = [prior["hybrid"][0] * BF / prior["B'"], prior["hybrid"][1] * BF / prior["B'"]]
            rows.append(dict(M_VL=mvl, truth=truth, y_obs=yobs, sigma=sm, BF_hybrid_over_Bprime=BF, posterior_hybrid_over_Bprime=post,
                             yH=[float(yH.min()), float(yH.max())], yB=[float(yB.min()), float(yB.max())]))
            print(f"   truth {truth:6s}, sigma {sm}: Bayes factor hybrid/B' = {BF:.3g}; posterior odds hybrid : B' = {post[0]:.3g}-{post[1]:.3g}")
res.update(control_172p57=yc, Mt=MT, rows=rows, prior=prior)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12907_fcc.json"), "w"), indent=1, default=float)
print(f"wrote data/toe_pass12907_fcc.json ({time.time() - T0:.0f} s)")
