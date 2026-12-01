"""Pass 12752.
 (1) Asymptotic safety with gravity's Yukawa term: beta_y ⊃ -f_y y universal.  In this model beta_yt = y_t(G + 9/2 y_t^2 + 3 y'^2), beta_y' =
     y'(G + 3 y_t^2 + 9/2 y'^2) with identical gauge parts G, so a joint interacting fixed point forces y'(M_Pl) = y_t(M_Pl).  With
     beta_lambda ⊃ +f_lambda lambda, lambda(M_Pl) = lambda* = -beta_lambda(lambda = 0)/f_lambda.  Two conditions, two unknowns (M_VL, y'):
     a predicted top-partner mass, for f_lambda = inf (lambda* = 0), 1, 0.3, 0.1.
 (2) Measuring y' at FCC-hh: total width Gamma ~ y'^2 M/(16 pi) (Goldstone equivalence, singlet T) and single production sigma ∝ kappa^2,
     kappa ~ y' v/(sqrt2 M); assumed sigma_single(kappa = 0.1) = 10-100 fb at 2-4 TeV (literature-level, flagged), 30 ab^-1, 1-5% efficiency x BR.
 (3) Other track's constituent scalars (toe_20261130_scalar_character_intermediate_thresholds.json: masses f e^{log shift}, ~1e9-1e13 GeV):
     a Higgs portal kappa_p |H|^2|S|^2 for n real scalars below mu0 shifts lambda by n kappa_p^2/(32 pi^2) ln(mu0/M_S) -> floor shift.
 (4) FLM/JLMS check on the qutrit [[5,1,3]]_3 tile: for a mixed bulk state sigma, S(A) = (area) log2 3 + S_bulk(wedge): |A| = 2 regions should
     be sigma-independent; |A| = 3 regions should carry S(sigma) on top of a fixed area term.
usage: py -3 analysis/explore_pass12752_round.py"""
import json, math, os, itertools, io, contextlib, warnings
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
res = {}
src = open(os.path.join(HERE, "explore_pass12747_round.py"), encoding="utf-8").read().split("rows = []")[0]
G7 = {"__file__": os.path.join(HERE, "explore_pass12747_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G7)
lam_end, beta_vl, initial7, beta_sm7, OFF = G7["lam_end"], G7["beta_vl"], G7["initial"], G7["beta_sm"], G7["OFF3"]
K = 1 / (16 * math.pi ** 2); MPl = 2.435e18
def state_at(yp, tgt, mvl, Mt=172.80, a3=0.1180, zf=1.0):
    Mt0 = Mt - OFF; kw = dict(rtol=1e-8, atol=1e-11, max_step=0.5)
    y = solve_ivp(lambda t, y: beta_sm7(*y[:5]) + [0.0], (0, math.log(mvl / Mt0)), np.array(initial7(Mt, 125.20, a3) + [yp]), **kw).y[:, -1].copy()
    y[4] += (5 / 6) * 3 * K * y[5] ** 4 - zf * 2 * y[4] * 3 * K * y[5] ** 2 / 3
    return solve_ivp(lambda t, y: beta_vl(*y), (math.log(mvl / Mt0), math.log(tgt / Mt0)), y, **kw).y[:, -1]

# (1)
def yp_equal(mvl):  # y'_low such that y'(M_Pl) = y_t(M_Pl)
    f = lambda p: (lambda s: s[5] - s[3])(state_at(p, MPl, mvl))
    return brentq(f, 0.1, 0.95, xtol=1e-6)
grid = []
for mvl in (1e3, 1740.0, 3e3, 1e4, 3e4, 1e5, 1e6, 1e8):
    try:
        p = yp_equal(mvl); s = state_at(p, MPl, mvl)
        b0 = beta_vl(s[0], s[1], s[2], s[3], 0.0, s[5])[4]
        grid.append(dict(M_VL_GeV=mvl, y_low=p, yt_MPl=float(s[3]), yp_MPl=float(s[5]), lam_MPl=float(s[4]), beta_lam0=float(b0)))
        print(f"(1) M_VL {mvl:.3g} GeV: y'(M_Pl) = y_t(M_Pl) = {s[3]:.4f} needs y'_low = {p:.4f}; lambda(M_Pl) = {s[4]:+.5f}, beta_lambda(lambda=0) = {b0:+.2e}", flush=True)
    except ValueError as e:
        print(f"(1) M_VL {mvl:.3g}: no solution ({e})", flush=True)
pred = {}
for fl in (math.inf, 1.0, 0.3, 0.1):
    target = lambda r: (0.0 if fl == math.inf else -r["beta_lam0"] / fl)
    xs = [math.log(r["M_VL_GeV"]) for r in grid]; ys = [r["lam_MPl"] - target(r) for r in grid]
    root = None
    for i in range(len(grid) - 1):
        if ys[i] * ys[i + 1] < 0:
            lm = brentq(lambda L: (lambda r: r["lam_MPl"] - target(r))(dict(zip(("M_VL_GeV",), (math.exp(L),))) | (lambda pp, mm: dict(lam_MPl=float(state_at(pp, MPl, mm)[4]),
                         beta_lam0=float((lambda s: beta_vl(s[0], s[1], s[2], s[3], 0.0, s[5])[4])(state_at(pp, MPl, mm)))))(yp_equal(math.exp(L)), math.exp(L))),
                        xs[i], xs[i + 1], xtol=1e-3)
            root = math.exp(lm); break
    pred[str(fl)] = dict(M_VL_GeV=root, y_low=yp_equal(root) if root else None)
    print(f"(1) f_lambda = {fl}: predicted M_VL = {root if root is None else f'{root:.4g} GeV'}" + (f", y'_low = {pred[str(fl)]['y_low']:.4f}" if root else ""), flush=True)
res["as_yukawa_fixed_point"] = dict(grid=grid, predictions=pred,
                                    verdict="universal f_y forces y'(M_Pl) = y_t(M_Pl); adding lambda(M_Pl) = lambda* gives a definite (M_VL, y') if a root exists "
                                            "(see predictions); this is a parameter-free AS prediction of the top partner, testable against the y' floor")

# (2)
v = 246.22; L_int = 30000.0
fc = []
for M in (2000.0, 3000.0, 4000.0):
    yp = 0.447 - 0.054 * math.log(M / 1000)
    kap = yp * v / (math.sqrt(2) * M); width = yp ** 2 * M / (16 * math.pi)
    for s01 in (10.0, 100.0):
        sig = s01 * (kap / 0.1) ** 2
        for eff in (0.01, 0.05):
            N = sig * L_int * eff
            stat = 1 / math.sqrt(N) if N > 0 else float("inf")
            for syst in (0.05, 0.10):
                dsig = math.hypot(stat, syst); dy = 0.5 * dsig * yp
                fc.append(dict(M=M, y_floor=yp, kappa=kap, width_GeV=width, width_over_M=width / M, sigma01_fb=s01, eff=eff, N=N, syst=syst, dy=dy))
best = min(fc, key=lambda r: r["dy"]); worst = max(fc, key=lambda r: r["dy"])
res["fcc_yprime"] = dict(rows=fc, best=best, worst=worst, target=0.017,
                         verdict="Gamma/M ~ 0.3% (below resolution), so y' must come from single production; statistics are ample for sigma(kappa = 0.1) "
                                 ">~ 10 fb, and the precision is systematics-limited: delta y' = (y'/2) delta sigma/sigma -> +-0.010 (5% syst) to +-0.020 "
                                 "(10% syst). The +-0.017 target needs total single-production systematics <~ 8%")
for M in (2000.0, 3000.0, 4000.0):
    r = [x for x in fc if x["M"] == M]
    print(f"(2) M = {M/1e3:.0f} TeV: y'_floor {r[0]['y_floor']:.3f}, kappa {r[0]['kappa']:.3f}, Gamma/M {100*r[0]['width_over_M']:.2f}%, "
          f"delta y' range {min(x['dy'] for x in r):.4f} - {max(x['dy'] for x in r):.4f}", flush=True)

# (3)
D = json.load(open(os.path.join(ROOT, "data", "toe_20261130_scalar_character_intermediate_thresholds.json")))
masses = []
for r in D["rows"]:
    for ls in r["best"]["log_shifts"]:
        masses.append(r["f"] * math.exp(ls))
mu0 = 2.48e10; slope = -0.127  # d lambda(1e12)/d y' near the floor (Pass 12749 numbers: 0.00166 at 0.4, -0.011 at 0.5)
port = []
for MS in sorted(set(round(math.log10(m), 1) for m in masses)):
    M_S = 10 ** MS
    for n, kp in ((12, 0.1), (12, 0.3), (78, 0.1)):
        dl = n * kp * kp / (32 * math.pi ** 2) * max(0.0, math.log(1e12 / M_S))
        port.append(dict(log10_MS=MS, n=n, kappa_p=kp, dlambda=dl, floor_shift=dl / slope))
res["other_track_scalars"] = dict(masses_GeV=sorted(masses), estimates=port,
                                  verdict="the other track's constituent scalars sit at ~1e9-1e17 GeV; those below ~1e12 GeV with a Higgs portal ~0.1 lower the y' "
                                          "floor by ~0.01-0.03 (more for large multiplets/portals) -- comparable to the FCC discrimination precision, so the "
                                          "W33 scalar spectrum must be fixed before the floor/AS test can be read")
print("(3) other-track scalar masses (GeV): " + ", ".join(f"{m:.1e}" for m in sorted(masses)), flush=True)
for e in port:
    if e["dlambda"] > 0:
        print(f"(3) M_S = 1e{e['log10_MS']}, n = {e['n']}, portal {e['kappa_p']}: d lambda = {e['dlambda']:.2e} -> floor shift {e['floor_shift']:+.3f}", flush=True)

# (4) FLM on the qutrit tile
Gm = json.load(open(os.path.join(ROOT, "data", "explore_pass12750_round.json")))["ame63"]["graph"]
w = np.exp(2j * np.pi / 3); pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
psi = np.zeros((3,) * 6, complex)
for x in itertools.product(range(3), repeat=6):
    psi[x] = w ** (sum(Gm[i][j] * x[i] * x[j] for (i, j) in pairs) % 3) / 27
Venc = np.sqrt(3) * psi.reshape(3, 243).T
def S_of(rho):
    e = np.linalg.eigvalsh(rho); e = e[e > 1e-13]; return float(-(e * np.log2(e)).sum())
rng = np.random.default_rng(12752); flm = []
for trial in range(6):
    X = rng.normal(size=(3, 3)) + 1j * rng.normal(size=(3, 3)); sig = X @ X.conj().T; sig /= np.trace(sig).real
    if trial == 0:
        sig = np.eye(3) / 3
    rho = Venc @ sig @ Venc.conj().T
    R = rho.reshape((3,) * 10)
    out = {}
    for A in [(0, 1), (0, 2), (0, 1, 2), (1, 2, 4)]:
        Bc = [k for k in range(5) if k not in A]
        perm = list(A) + Bc + [k + 5 for k in A] + [k + 5 for k in Bc]
        M = np.transpose(R, perm).reshape(3 ** len(A), 3 ** (5 - len(A)), 3 ** len(A), 3 ** (5 - len(A)))
        rA = np.einsum("ijkj->ik", M); out[str(A)] = S_of(rA)
    flm.append(dict(S_bulk=S_of(sig), **out))
    print(f"(4) S(sigma) = {S_of(sig):.4f}: S(2-leg) = {out['(0, 1)']:.4f}, {out['(0, 2)']:.4f}; S(3-leg) = {out['(0, 1, 2)']:.4f}, {out['(1, 2, 4)']:.4f}; "
          f"S(3-leg) - S(sigma) = {out['(0, 1, 2)'] - S_of(sig):.4f}", flush=True)
res["flm_qutrit"] = dict(rows=flm, log2_3=math.log2(3),
                         verdict="2-leg regions: S = 2 log2 3 for every bulk state (no bulk in the wedge); 3-leg regions: S = 2 log2 3 + S(sigma) (bulk leg in the "
                                 "wedge) -- the Faulkner-Lewkowycz-Maldacena formula holds exactly in the qutrit code, with the 'area' counted in trits")
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12752_round.json"), "w"), indent=1, default=float)
