"""Pass 12933 (Claude track): intermediate-scale SUSY with tan beta = 1 (the one known derivation of lambda(mu0) = 0, Pass 12932) worked out,
 and the prescription Bayes factor made self-consistent.
 (1) PQ scale in intermediate SUSY: a flat-direction PQ field lifted by W = X^(n)/M^(n-3) gives f_a ~ (m_soft M^(n-3))^(1/(n-2)); Kim-Nilles
     mu ~ f_a^2/M with mu ~ M_SS (tan beta = 1 needs mu ~ m_soft) gives f_a ~ sqrt(M_SS M). Axion mass, misalignment angle, isocurvature bound.
 (3) Proton decay through X bosons at the F-theory unification scale M_c ~ 3e14 (1206.2655), tau ~ 1e35-1e36 yr (M_X/1e16)^4.
 (4) Threshold tolerance: lambda_SM(M_SS) = (g^2+g'^2)/8 cos^2 2beta + 3 y_t^4/(8 pi^2) Xt^2 (1 - Xt^2/12) (degenerate stops); both terms >= 0
     for Xt^2 <= 12, so M_SS <= mu0 always there; how far below.
 (5) Self-consistent prescription BF: n_s from CMB-SPA+DESI is 0.9737 +- 0.0025 in LCDM but the Planck+DESI shift vanishes in w0wa
     (0.9638 +- 0.0038), McDonough-Ferreira 2512.05108 Tables 1-3. Each dark-energy hypothesis carries its own n_s.
usage: py -3 analysis/toe_pass12933_round.py   (~1 min)"""
import io, contextlib, json, math, os
import numpy as np
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
run, beta_sm, mu0 = G3["G85"]["run"], G3["G85"]["beta_sm"], G3["mu0"]
MP = 2.435e18; Mt = 172.71
m0 = mu0(Mt, a3=0.1180)

# ---- (1) axion scale
ax = {}
for lab, f in (("n=4 flat direction / Kim-Nilles, f = sqrt(M_SS Mbar)", math.sqrt(m0 * MP)), ("n=5", (m0 * MP ** 2) ** (1 / 3)),
               ("f_a = M_SS (completion A's coincidence)", m0)):
    ma = 5.69 * 1e12 / f
    theta = math.sqrt(0.12 / (0.12 * (f / 9e11) ** 1.165)) if f > 9e11 else None
    Hmax = 2.5e7 * (f / 1e12) ** 0.408  # isocurvature bound on H_inf for pre-inflation axion DM (order of magnitude)
    ax[lab] = dict(f_a=f, m_a_ueV=ma, theta_for_all_DM=theta, H_inf_max_iso=Hmax)
    print(f"(1) {lab:52s}: f_a = {f:.1e}, m_a = {ma:.3g} ueV" + (f", theta_i = {theta:.3f}, H_inf <~ {Hmax:.0e}" if theta else ""))
res["axion"] = ax

# ---- (3) proton decay at M_c
for M in (3e14, 1e15):
    lo, hi = 1e35 * (M / 1e16) ** 4, 1e36 * (M / 1e16) ** 4
    res[f"proton_MX_{M:.0e}"] = dict(tau_lo=lo, tau_hi=hi, superK=2.4e34, factor_short=2.4e34 / hi)
    print(f"(3) X bosons at {M:.0e}: tau(p -> e+ pi0) ~ {lo:.0e}-{hi:.0e} yr vs Super-K 2.4e34: short by >= {2.4e34 / hi:.0e}")

# ---- (4) threshold tolerance
sol, Mt0 = run(Mt, a3=0.1180)
t0 = math.log(m0 / Mt0); gY, g2, g3, yt, lam = sol.sol(t0)[:5]
bl = beta_sm(gY, g2, g3, yt, lam)[4]
dmax = 3 * yt ** 4 / (8 * math.pi ** 2) * 6 * (1 - 6 / 12)  # Xt^2 = 6 maximises Xt^2(1 - Xt^2/12)
dlog = dmax / abs(bl)
res["threshold"] = dict(mu0=m0, beta_lambda=bl, yt=yt, dlam_max=dmax, M_SS_min_over_mu0=math.exp(-dlog),
                        dMt_equiv=dlog / math.log(10) / 1.395)
print(f"(4) at mu0 = {m0:.2e}: beta_lambda = {bl:+.2e}, y_t = {yt:.3f}; maximal-mixing stops add dlambda <= {dmax:.4f} -> M_SS down to "
      f"{math.exp(-dlog):.2f} mu0 ({dlog / math.log(10) / 1.395:.2f} GeV in M_t); tan beta = 1 with small mixing pins M_SS = mu0")

# ---- (5) self-consistent prescription BF
def gavg(lo, hi, m, s, n=600):
    xs = np.linspace(lo, hi, n); return float(np.mean(np.exp(-0.5 * ((xs - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))))
fc = json.load(open(os.path.join(ROOT, "data", "toe_pass12932_round.json")))["critical"]["fraction_fine"]
LII = lambda m, s: (1 - fc) * gavg(0.955, 0.9649, m, s) + fc * gavg(0.967, 0.980, m, s)
LI = lambda m, s: gavg(0.950, 0.990, m, s)
ZL, ZC, ZHD = 1.0, math.exp(-2.16), math.exp(0.30)  # Pass 12929 evidences relative to LCDM (HD bounded: Delta chi2 -0.59)
thr = 1 / (0.5 * 0.036 + 0.5)
cases = {"CMB-SPA + DESI (LCDM 0.9737 +- 0.0025; w0wa ~ Planck+DESI 0.9638 +- 0.0038)": ((0.9737, 0.0025), (0.9638, 0.0038)),
         "CMB-SPA alone (0.9693 +- 0.0029 either way)": ((0.9693, 0.0029), (0.9693, 0.0029))}
bf = {}
for lab, (lc, wc) in cases.items():
    ZI = 0.5 * ZL * LI(*lc) + 0.5 * ZC * LI(*wc)
    ZII = ZHD * LII(*lc)
    bf[lab] = dict(Z_I=ZI, Z_II=ZII, BF_I_II=ZI / ZII * thr)
    print(f"(5) {lab}: BF(I : II) = {ZI / ZII * thr:.1f}")
res["prescription_BF_consistent"] = bf
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12933_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12933_round.json")
