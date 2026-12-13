"""Pass 12948 (Claude track): response to the parallel commit eadb98b91 (analysis/TOE_20261213_NATIVE_CRYSTAL_EMERGENT_SPACETIME.md).
 (A) Their rank-3 cup texture is symmetric with zero diagonal. As a Majorana neutrino matrix (charged leptons diagonal) it is the Zee-Wolfenstein form,
     excluded by solar mixing (He hep-ph/0307172). Scan all real/complex zero-diagonal symmetric matrices (their Higgs vevs free): best fit to
     dm21/dm31 = 0.0296, sin^2 12 = 0.307 +- 0.013, sin^2 13 = 0.0222 +- 0.0007, sin^2 23 = 0.55 +- 0.02 (NuFIT-like), both orderings.
 (B) Their finite N = 1 Spin(8) theory fixes y^2 = (7/8) g^2 (one-loop anomalous dimension proportional to 8 y^2 - 7 g^2). Read - conditionally - as
     a finite-unified-theory (FUT) gauge-top-Yukawa boundary y_t(M_X) = c g_2(M_X), and closed with tan beta = 1 SUSY at M_SS = mu0(M_t)
     (lambda(M_SS) = 0 derived, Passes 12932-12933): SM two-loop (Pass 12685 machinery) to M_SS, MSSM one-loop above (y_MSSM = y_SM/sin beta);
     c(M_t) = y_t(M_X)/g_2(M_X) for M_X = 1e14-2e16. Predicted M_t where c = sqrt(7/8).
 (C) Light cones of their crystal: elastic longitudinal/transverse speeds sqrt(lambda+2mu) vs sqrt(mu) (their Lame lambda = 15/7, mu = 27/14),
     scalar vs spinor walk speeds 1/2 vs 1/(4 sqrt2).
 (D) Lepton Bayes factor F = (1,1,0) vs hierarchical from Pass 12946.
usage: py -3 analysis/toe_pass12948_round.py   (~3 min)"""
import io, contextlib, json, math, os
import numpy as np
from scipy.optimize import minimize, brentq
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}

# ---- (A) Zee-Wolfenstein
def pmns_obs(M):
    w, U = np.linalg.eigh(M @ M.conj().T)  # ascending m^2
    m2 = w
    return m2, U
def chi2_zw(p, order):
    a, b, c, ph1, ph2 = p
    M = np.array([[0, a, b * np.exp(1j * ph1)], [a, 0, c * np.exp(1j * ph2)], [b * np.exp(1j * ph1), c * np.exp(1j * ph2), 0]])
    m2, U = pmns_obs(M)
    if order == "NO":
        d21, d31 = m2[1] - m2[0], m2[2] - m2[0]; cols = [0, 1, 2]
    else:
        d21, d31 = m2[2] - m2[1], m2[2] - m2[0]; cols = [1, 2, 0]
    if d31 <= 0: return 1e9
    U = U[:, cols]
    s13 = abs(U[0, 2]) ** 2; s12 = abs(U[0, 1]) ** 2 / max(1 - s13, 1e-12); s23 = abs(U[1, 2]) ** 2 / max(1 - s13, 1e-12)
    r = d21 / d31 if order == "NO" else d21 / (m2[2] - m2[0])
    return ((r - 0.0296) / 0.001) ** 2 + ((s12 - 0.307) / 0.013) ** 2 + ((s13 - 0.0222) / 0.0007) ** 2 + ((s23 - 0.55) / 0.02) ** 2
zw = {}
rng = np.random.default_rng(1)
for order in ("NO", "IO"):
    best = None
    for _ in range(300):
        x0 = np.concatenate([rng.uniform(-1, 1, 3), rng.uniform(0, 2 * np.pi, 2)])
        o = minimize(lambda p: chi2_zw(p, order), x0, method="Nelder-Mead", options=dict(maxiter=4000, xatol=1e-9, fatol=1e-9))
        if best is None or o.fun < best.fun: best = o
    zw[order] = dict(chi2_min=float(best.fun), params=list(best.x))
    print(f"(A) zero-diagonal symmetric Majorana matrix (complex), {order}: best chi2 = {best.fun:.1f} for 4 observables (5 parameters)")
res["zee_wolfenstein"] = zw

# ---- (B) finite gauge-Yukawa closure
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
run, mu0f = G3["G85"]["run"], G3["mu0"]
def c_of(Mt, MX, a_s=0.1180):
    MSS = mu0f(Mt, a3=a_s)
    sol, Mt0 = run(Mt, a3=a_s)
    gY, g2, g3, yt, lam = sol.sol(math.log(MSS / Mt0))[:5]
    g1 = math.sqrt(5 / 3) * gY
    y = yt * math.sqrt(2)  # tan beta = 1: y_SM = y_MSSM sin beta
    def rhs(t, v):
        g1_, g2_, g3_, y_ = v
        k = 1 / (16 * math.pi ** 2)
        return [k * 33 / 5 * g1_ ** 3, k * 1 * g2_ ** 3, k * (-3) * g3_ ** 3, k * y_ * (6 * y_ ** 2 - 16 / 3 * g3_ ** 2 - 3 * g2_ ** 2 - 13 / 15 * g1_ ** 2)]
    s = solve_ivp(rhs, (math.log(MSS), math.log(MX)), [g1, g2, g3, y], rtol=1e-8)
    g1X, g2X, g3X, yX = s.y[:, -1]
    return dict(MSS=MSS, y_MSS=y, yX=yX, g2X=g2X, g3X=g3X, c2=yX / g2X, c3=yX / g3X)
cl = {}
target = math.sqrt(7 / 8)
for MX in (1e14, 1e15, 1e16):
    for which in ("c2", "c3"):
        f = lambda m: c_of(m, MX)[which] - target
        try:
            mt = brentq(f, 171.3, 176.0, xtol=1e-3)
        except ValueError:
            mt = None
        cl[f"M_X {MX:.0e}, y = c g{which[-1]}"] = dict(Mt_pred=mt, c_at_17271=c_of(172.71, MX)[which])
        print(f"(B) M_X {MX:.0e}, y_t(M_X) = sqrt(7/8) g{which[-1]}: predicted M_t = {mt if mt is None else round(mt, 2)}; at M_t 172.71 the ratio is {c_of(172.71, MX)[which]:.3f}")
res["finite_closure"] = cl
sens = (c_of(172.81, 1e15)["c2"] - c_of(172.61, 1e15)["c2"]) / 0.2
res["dc_dMt"] = sens
print(f"(B) sensitivity dc/dM_t = {sens:.3f} per GeV at M_X 1e15 (c = y_t/g2)")

# ---- (C) light cones
lam, mu = 15 / 7, 27 / 14
cL, cT = math.sqrt(lam + 2 * mu), math.sqrt(mu)
res["crystal_speeds"] = dict(c_L_over_c_T=cL / cT, scalar_over_spinor=(0.5) / (1 / (4 * math.sqrt(2))))
print(f"(C) crystal: c_L/c_T = {cL / cT:.3f}; scalar/spinor walk speed = {0.5 / (1 / (4 * math.sqrt(2))):.3f}: at least three distinct cones")

# ---- (D)
l46 = json.load(open(os.path.join(ROOT, "data", "toe_pass12946_flavour.json")))["leptons"]
res["lepton_BF_parallel_vs_hier"] = l46["parallel L = (0,0,1)"]["P"] / l46["hierarchical L = (2,1,0)"]["P"]
res["lepton_BF_parallel_vs_anarchy"] = l46["parallel L = (0,0,1)"]["P"] / l46["anarchy L = (0,0,0)"]["P"]
print(f"(D) lepton likelihood ratio parallel/hierarchical = {res['lepton_BF_parallel_vs_hier']:.1f}, parallel/anarchy = {res['lepton_BF_parallel_vs_anarchy']:.1f}")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12948_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12948_round.json")

# ---- (B2) the finite SU(5) relation g_t^2 = (8/5) g^2 (Kapetanakis-Mondragon-Zoupanos hep-ph/9210218 eqs. 7, 11; M_X = 2e16) in the same closure
fut = {}
cF = math.sqrt(8 / 5)
for MX in (1e16, 2e16):
    for which in ("c2", "c3"):
        f = lambda m: c_of(m, MX)[which] - cF
        try:
            mt = brentq(f, 171.3, 176.0, xtol=1e-3)
        except ValueError:
            mt = None
        d = c_of(mt, MX) if mt else None
        fut[f"M_X {MX:.0e}, g = g{which[-1]}"] = dict(Mt_pred=mt, M_SS=d["MSS"] if d else None)
        print(f"(B2) FUT g_t^2 = (8/5) g^2 at M_X {MX:.0e} with g = g{which[-1]}: predicted M_t = {mt:.2f} GeV, M_SS = mu0 = {d['MSS']:.1e}" if mt else f"(B2) {MX:.0e} g{which[-1]}: no solution")
# bottom companion: g_b^2 = (6/5) g^2 gives y_b(MSSM) ~ 1.1 g at M_X -> m_b ~ O(m_t) at tan beta = 1 unless the light H_d mixes away from the coupled doublet
res["fut_closure"] = fut
res["fut_bottom_note"] = "g_b^2 = g_tau^2 = (6/5) g^2 needs effective light-H_d suppression ~ m_b/m_t ~ 0.02 at tan beta = 1 (FUT used tan beta ~ 54)"
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12948_round.json"), "w"), indent=1, default=float)

# ---- (B3) robustness of the FUT closure: two-loop MSSM running (Martin-Vaughn y_t, no y_b), alpha_s, M_SS threshold +-2% on y_t
B_MS = np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]]); b_MS = np.array([33 / 5, 1, -3])
def c_of2(Mt, MX, a_s=0.1180, thr=1.0, gsel=2):
    MSS = mu0f(Mt, a3=a_s)
    sol, Mt0 = run(Mt, a3=a_s)
    gY, g2, g3, yt, lam = sol.sol(math.log(MSS / Mt0))[:5]
    v0 = [math.sqrt(5 / 3) * gY, g2, g3, yt * math.sqrt(2) * thr]
    def rhs(t, v):
        g = np.array(v[:3]); y = v[3]; k = 1 / (16 * math.pi ** 2)
        a = g ** 2
        dg = k * b_MS * g ** 3 + k * k * g ** 3 * (B_MS @ a) - k * k * g ** 3 * np.array([26 / 5, 6, 4]) * y * y
        g1s, g2s, g3s = a
        b1 = y * (6 * y * y - 16 / 3 * g3s - 3 * g2s - 13 / 15 * g1s)
        b2 = y * (-22 * y ** 4 + y * y * (16 * g3s + 6 * g2s + 6 / 5 * g1s) - 16 / 9 * g3s ** 2 + 8 * g3s * g2s + 136 / 45 * g3s * g1s
                  + 15 / 2 * g2s ** 2 + g2s * g1s + 2743 / 450 * g1s ** 2)
        return list(dg) + [k * b1 + k * k * b2]
    s = solve_ivp(rhs, (math.log(MSS), math.log(MX)), v0, rtol=1e-8)
    gX = s.y[:3, -1]; yX = s.y[3, -1]
    return yX / gX[gsel - 1]
rob = {}
for a_s in (0.1180, 0.1183):
    for thr in (0.98, 1.0, 1.02):
        for gsel in (2, 3):
            try:
                mt = brentq(lambda m: c_of2(m, 2e16, a_s, thr, gsel) - cF, 171.3, 176.0, xtol=1e-3)
            except ValueError:
                mt = None
            rob[f"a_s {a_s}, thr {thr}, g{gsel}"] = mt
            print(f"(B3) two-loop MSSM, alpha_s {a_s}, y_t threshold x{thr}, g{gsel}: predicted M_t = {mt:.2f}" if mt else f"(B3) {a_s} {thr} g{gsel}: none")
vals = [v for v in rob.values() if v]
res["fut_robustness"] = dict(cases=rob, range=[min(vals), max(vals)])
# look-elsewhere for the coefficient: window of c that reproduces M_t 172.71 +- 0.23 vs log-uniform c over [0.5, 2]
cw = [c_of2(172.48, 2e16), c_of2(172.94, 2e16)]
res["fut_lookelsewhere"] = dict(c_window=cw, P_random_c=abs(math.log(cw[1] / cw[0])) / math.log(4), trials=2)
print(f"(B3) c window reproducing M_t 172.71 +- 0.23: {min(cw):.3f}-{max(cw):.3f}; P(random log-uniform c in [0.5,2]) = {abs(math.log(cw[1] / cw[0])) / math.log(4):.3f} (x2 trials)")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12948_round.json"), "w"), indent=1, default=float)
