"""Pass 12932 (Claude track): five follow-ups (Pass 12931).
 (1) Critical scale-invariant (Higgs-dilaton / Higgs) inflation: Einstein-frame plateau U = lambda(h) M^4/(4 xi^2) (1 - e^{-2chi/sqrt6})^2,
     h^2 = (M^2/xi)(e^{2chi/sqrt6} - 1), with lambda(h) = lambda_c + B ln^2(h/h_c), B from the SM running near its minimum (two-loop, as in 12918).
     Scan (lambda_c, h_c): n_s, r at N = 56, xi fixed by A_s. Fraction of the scanned critical space reaching n_s >= 0.967.
 (2) Joint Bayes factor prescription I (C's) vs II (exact scale invariance) from n_s, the Higgs-inflation threshold and dark energy.
 (3) Intermediate-scale SUSY with tan beta = 1 (Ibanez-Valenzuela 1301.5167; Ibanez-Marchesano-Regalado-Valenzuela 1206.2655: M_SS ~ 5e10;
     Unwin 2609.28740): tree level lambda(M_SS) = (g^2+g'^2)/8 cos^2 2beta >= 0 => M_SS <= mu0, equality at tan beta = 1. One-loop unification
     with MSSM above M_SS = mu0. Higgsino-DM bound m_chi >~ 7.8e10 (Unwin; cf. Pass 12731) as a top-mass bound.
 (4) Top-mass combination (toponium 172.80 +- 0.26, direct 172.56 +- 0.31; correlation rho = 0-0.5).
 (5) Gravitational correction to the bounce, Salvio-Strumia-Tetradis-Urbano 1608.02555 Eq. 14: Delta S = 32 pi^2 (1+6 xi)^2/(45 (R Mbar lambda)^2),
     minimised over R; vanishes at the conformal xi = -1/6 (their convention = 2504.17846's).
usage: py -3 analysis/toe_pass12932_round.py   (~5 min)"""
import io, contextlib, json, math, os
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.integrate import quad

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
run, mu0 = G3["G85"]["run"], G3["mu0"]
MP = 2.435e18; TU = 13.8e9 * 3.156e7 / 6.582e-25

def lam_curve(Mt, a_s=0.1180):
    sol, Mt0 = run(Mt, a3=a_s)
    ts = np.linspace(math.log(1e9 / Mt0), sol.t[-1], 500); ys = sol.sol(ts)
    return Mt0, ts, ys

# ---- (1) critical inflation
Mt0, ts, ys = lam_curve(172.80)
i = int(np.argmin(ys[4])); dt = ts[1] - ts[0]
B = float((ys[4][i + 1] - 2 * ys[4][i] + ys[4][i - 1]) / dt ** 2 / 2)
print(f"(1) SM quartic near its minimum: lambda ~ lambda_min + B ln^2(mu/mu_min), B = {B:.2e}")
s6 = math.sqrt(6)
def infl(lc, hc_over):  # hc in units of M/sqrt(xi); returns n_s, r at N=56 (xi from A_s)
    lamf = lambda x: lc + B * math.log(x / hc_over) ** 2  # x = h sqrt(xi)/M
    def U(c):
        x = math.sqrt(math.exp(2 * c / s6) - 1)
        return lamf(x) * (1 - math.exp(-2 * c / s6)) ** 2
    def dU(c, e=1e-4): return (U(c + e) - U(c - e)) / (2 * e)
    def d2U(c, e=1e-3): return (U(c + e) - 2 * U(c) + U(c - e)) / e ** 2
    eps = lambda c: 0.5 * (dU(c) / U(c)) ** 2
    try:
        ce = brentq(lambda c: eps(c) - 1, 0.3, 3.0)
    except ValueError:
        return None
    c, N = ce, 0.0
    while N < 56 and c < 25:
        g = dU(c)
        if g <= 0 or U(c) <= 0:
            return None
        h = 2e-3; N += U(c) / g * h; c += h
    if N < 56:
        return None
    e, eta = eps(c), d2U(c) / U(c)
    return 1 - 6 * e + 2 * eta, 16 * e
grid = []
for lc in (1e-6, 3e-6, 1e-5, 3e-5, 1e-4, 1e-3):
    for hco in (0.5, 1, 2, 4, 8, 16, 32):
        o = infl(lc, hco)
        if o:
            grid.append(dict(lambda_c=lc, h_c=hco, n_s=o[0], r=o[1]))
ok = [g for g in grid if 0.967 <= g["n_s"] <= 0.980 and g["r"] < 0.036]
res["critical"] = dict(B=B, grid=grid, fraction_ns_ge_0967=len(ok) / max(len(grid), 1), examples=ok[:4])
print(f"(1) critical scan: {len(grid)} viable points, {len(ok)} with 0.967 <= n_s <= 0.980 and r < 0.036 (fraction {len(ok) / max(len(grid), 1):.2f})")
for g in ok[:4]:
    print(f"    lambda_c {g['lambda_c']:.0e}, h_c {g['h_c']}: n_s {g['n_s']:.4f}, r {g['r']:.4f}")

# ---- (4) top-mass combination
comb = {}
for rho in (0.0, 0.3, 0.5):
    a, b = 0.26, 0.31; C = np.array([[a * a, rho * a * b], [rho * a * b, b * b]]); Ci = np.linalg.inv(C); one = np.ones(2)
    w = Ci @ one / (one @ Ci @ one); m = float(w @ np.array([172.80, 172.56])); s = float(1 / math.sqrt(one @ Ci @ one))
    sd = math.sqrt(a * a + b * b - 2 * rho * a * b)
    comb[str(rho)] = dict(Mt=m, sigma=s, diff_sigma=0.24 / sd, mu0=mu0(m, a3=0.1180))
    print(f"(4) rho {rho}: combined M_t = {m:.3f} +- {s:.3f}; split = {0.24 / sd:.1f} sigma; mu0 = {comb[str(rho)]['mu0']:.2e}")
res["top_combination"] = comb
Mtc, sMt = comb["0.3"]["Mt"], comb["0.3"]["sigma"]

# ---- (3) intermediate SUSY
mu0c = mu0(Mtc, a3=0.1180)
Mt_higgsino = brentq(lambda m: math.log10(mu0(m, a3=0.1180)) - math.log10(7.8e10), 171.5, 173.5, xtol=1e-3)
Mt_ibanez = brentq(lambda m: math.log10(mu0(m, a3=0.1180)) - math.log10(5e10), 171.5, 173.5, xtol=1e-3)
# one-loop unification: SM to mu0, MSSM above (GUT-normalised alpha1); inputs at M_Z
ai = np.array([59.0, 29.6, 8.47]); bSM = np.array([41 / 10, -19 / 6, -7]); bMS = np.array([33 / 5, 1, -3]); MZ = 91.19
def inv(mu):
    t1 = math.log(min(mu, mu0c) / MZ); t2 = max(0.0, math.log(mu / mu0c))
    return ai - bSM / (2 * math.pi) * t1 - bMS / (2 * math.pi) * t2
M12 = brentq(lambda lm: inv(math.exp(lm))[0] - inv(math.exp(lm))[1], math.log(1e12), math.log(1e18))
a12 = inv(math.exp(M12)); mism = a12[2] - a12[0]
smM12 = brentq(lambda lm: ai[0] - bSM[0] / (2 * math.pi) * (lm - math.log(MZ)) - (ai[1] - bSM[1] / (2 * math.pi) * (lm - math.log(MZ))), math.log(1e10), math.log(1e18))
smm = (ai[2] - bSM[2] / (2 * math.pi) * (smM12 - math.log(MZ))) - (ai[0] - bSM[0] / (2 * math.pi) * (smM12 - math.log(MZ)))
res["intermediate_susy"] = dict(M_SS_max_equals_mu0=mu0c, Mt_for_higgsino_DM_max=Mt_higgsino, pull_higgsino=(Mtc - Mt_higgsino) / sMt,
                                Mt_for_Ibanez_MSS_5e10=Mt_ibanez, pull_ibanez=(Mtc - Mt_ibanez) / sMt,
                                unif_M12=math.exp(M12), alpha3inv_minus_alpha12inv=mism, SM_alpha3inv_mismatch=smm, SM_M12=math.exp(smM12))
print(f"(3) tan beta = 1: M_SS = mu0 = {mu0c:.2e} (combined M_t {Mtc:.2f}); Higgsino DM (m_chi >= 7.8e10 <= M_SS) needs M_t <= {Mt_higgsino:.2f} "
      f"({(Mtc - Mt_higgsino) / sMt:+.1f} sigma); Ibanez et al. M_SS ~ 5e10 <-> M_t = {Mt_ibanez:.2f} ({(Mtc - Mt_ibanez) / sMt:+.1f} sigma)")
print(f"    one loop: alpha1 = alpha2 at {math.exp(M12):.1e}, alpha3^-1 off by {mism:+.2f} (SM alone: {math.exp(smM12):.1e}, {smm:+.2f})")

# ---- (5) gravitational bounce
def bounce_grav(Mt, xi):
    Mt0, ts, ys = lam_curve(Mt)
    lam = lambda lm: float(np.interp(lm, ts + math.log(Mt0), ys[4]))
    def S(lm):
        l = lam(lm)
        if l >= 0: return 1e9
        R = math.exp(-lm)
        return 8 * math.pi ** 2 / (3 * abs(l)) + 32 * math.pi ** 2 * (1 + 6 * xi) ** 2 / (45 * (R * MP * l) ** 2)
    o = minimize_scalar(S, bounds=(math.log(1e14), math.log(2e18)), method="bounded")
    mu = math.exp(o.x)
    return dict(S=o.fun, mu_b=mu, log10p=4 * math.log10(mu * TU) - o.fun / math.log(10))
gb = {}
for Mt in (172.56, 172.80, 178.0):
    for xi in (0.0, -1 / 6, 1.0):
        gb[f"{Mt}, xi={xi:.3f}"] = bounce_grav(Mt, xi)
        b = gb[f"{Mt}, xi={xi:.3f}"]
        print(f"(5) M_t {Mt}, xi {xi:+.3f}: S = {b['S']:.0f} at mu {b['mu_b']:.1e}, log10 P = {b['log10p']:.0f}")
Mlife = {}
for xi in (0.0, -1 / 6):
    Mlife[f"{xi:.3f}"] = brentq(lambda m: bounce_grav(m, xi)["log10p"], 176.0, 184.0, xtol=2e-2)
    print(f"(5) lifetime boundary with gravity, xi {xi:+.3f}: M_t = {Mlife[f'{xi:.3f}']:.2f}")
res["grav_bounce"] = gb; res["lifetime_boundary"] = Mlife

# ---- (2) joint Bayes factor I : II
def gauss_avg(lo, hi, m, s, n=400):
    xs = np.linspace(lo, hi, n); return float(np.mean(np.exp(-0.5 * ((xs - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))))
# fraction of the critical parameter box (log-uniform lambda_c 1e-8..1e-3, h_c 2^-2..2^7) reaching the n_s window with r < 0.036, from the
# fine scan (41 x 28 grid, data/toe_pass12932_critical_scan.json); the coarse 6 x 7 grid above found none (sampling artefact, see the round doc)
cs_path = os.path.join(ROOT, "data", "toe_pass12932_critical_scan.json")
cs = json.load(open(cs_path)) if os.path.exists(cs_path) else None
fc = sum(1 for p in cs["points"] if 0.967 <= p[0] <= 0.98 and p[1] < 0.036) / (41 * 28) if cs else res["critical"]["fraction_ns_ge_0967"]
res["critical"]["fraction_fine"] = fc
bf = {}
for lab, (m, s) in {"CMB-SPA": (0.9679, 0.0033), "CMB-SPA+DESI": (0.9726, 0.0028)}.items():
    LII = (1 - fc) * gauss_avg(0.955, 0.9649, m, s) + fc * gauss_avg(0.967, 0.980, m, s)
    LI = gauss_avg(0.950, 0.990, m, s)
    ns_f = LI / LII
    thr_f = 1 / (0.5 * 0.036 + 0.5)          # II: half the time Higgs inflaton needing a ~1.8-sigma-loop jump (P~0.036)
    de_f = 0.5 * math.exp(-0.3) + 0.5 * math.exp(-2.45)  # I's DE prior: half LCDM, half CPL; II = bounded HD (Pass 12929)
    bf[lab] = dict(n_s=ns_f, threshold=thr_f, dark_energy=de_f, total=ns_f * thr_f * de_f)
    print(f"(2) BF(I : II) with {lab}: n_s {ns_f:.2f} x threshold {thr_f:.2f} x dark energy {de_f:.2f} = {ns_f * thr_f * de_f:.2f}")
res["prescription_BF"] = bf
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12932_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12932_round.json")
