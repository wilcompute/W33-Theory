"""Pass 12951 (Claude track).
 (1) Published finite models and tan beta: finite SU(5) fixes g_b = g_tau (hep-ph/9210218), finite SU(3)^3 fixes f_t ~ f_b with f^2 = (16/9) g^2
     (hep-ph/0407236 eq. 5.10-5.22, 0910.0501 eq. 7); both third-generation relations need tan beta ~ 50, against tan beta = 1 for lambda(M_SS) = 0.
     SU(3)^3's c = 4/3 in the tan beta = 1 closure.
 (2) tan beta map: M_SS from lambda_SM(M_SS) = (g2^2 + gY^2) cos^2(2 beta)/8 (tree), y_t/sin beta, y_b/cos beta, y_tau/cos beta into MSSM (two-loop gauge,
     one-loop Yukawas) up to M_23; c = y_t/g and y_b/y_tau, y_t/y_b at M_23, at M_t = 172.71.
 (3) Kinetic-metric rescue of the parallel rank-3 texture (eadb98b91 sec. 8; 7e9b12c28 sec. 6 notes left/right kinetic metrics may differ after Wilson
     breaking): Y = D_L S D_R with their sign pattern S = [[0,-1,1],[-1,0,-1],[1,-1,0]], D = diag(eps^l), D_R = diag(eps^r), eps = 0.2; fraction of
     (l, r) in {0..5}^6 hitting up-type m_c/m_t 1/290 and m_u/m_c 1/600 within 0.5 dex.
 (4) GUT-threshold error of the top hit: Delta alpha^-1 = +-1 (typical SU(5) heavy thresholds) and +-1% on y_t at M_X.
usage: py -3 analysis/toe_pass12951_round.py"""
import io, contextlib, itertools, json, math, os
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); res = {}
src = open(os.path.join(HERE, "toe_pass12703_round.py"), encoding="utf-8").read().split("# ======================================================================= (1)")[0]
G3 = {"__file__": os.path.join(HERE, "toe_pass12703_round.py")}
with contextlib.redirect_stdout(io.StringIO()):
    exec(src, G3)
run = G3["G85"]["run"]
B_MS = np.array([[199 / 25, 27 / 5, 88 / 5], [9 / 5, 25, 24], [11 / 5, 9, 14]]); b_MS = np.array([33 / 5, 1, -3]); k = 1 / (16 * math.pi ** 2)
sol, Mt0 = run(172.71, a3=0.1180)
def sm_yb(t_end):
    def f(t, v):
        yb, yta = v; gY, g2, g3, yt = sol.sol(t)[:4]; Y2 = 3 * yt ** 2 + 3 * yb ** 2 + yta ** 2
        return [k * yb * (1.5 * (yb ** 2 - yt ** 2) + Y2 - 8 * g3 ** 2 - 9 / 4 * g2 ** 2 - 5 / 12 * gY ** 2), k * yta * (1.5 * yta ** 2 + Y2 - 9 / 4 * g2 ** 2 - 15 / 4 * gY ** 2)]
    return solve_ivp(f, (0, t_end), [0.0156, 0.0100], rtol=1e-8).y[:, -1]
def mssm(t0, v0):
    def rhs(t, v):
        g = np.array(v[:3]); y, yb, yta = v[3:]; a = g ** 2; g1s, g2s, g3s = a
        dg = k * b_MS * g ** 3 + k * k * g ** 3 * (B_MS @ a)
        return list(dg) + [k * y * (6 * y * y + yb * yb - 16 / 3 * g3s - 3 * g2s - 13 / 15 * g1s),
                           k * yb * (6 * yb * yb + y * y + yta * yta - 16 / 3 * g3s - 3 * g2s - 7 / 15 * g1s),
                           k * yta * (4 * yta * yta + 3 * yb * yb - 3 * g2s - 9 / 5 * g1s)]
    s = solve_ivp(rhs, (t0, math.log(1e19)), v0, rtol=1e-7, dense_output=True)
    ts = np.linspace(math.log(1e14), s.t[-1], 2000); ys = s.sol(ts)
    ai = 4 * math.pi / ys[:3] ** 2; i = int(np.argmin(np.abs(ai[1] - ai[2])))
    return dict(M23=math.exp(ts[i]), c=ys[3, i] / ys[1, i], btau=ys[4, i] / ys[5, i], tb=ys[3, i] / ys[4, i])
tanmap = {}
tmax = sol.t[-1]
for tb in (1.0, 1.2, 1.5, 2.0, 3.0, 5.0, 10.0, 30.0, 50.0):
    c2b = ((1 - tb ** 2) / (1 + tb ** 2)) ** 2
    f = lambda t: sol.sol(t)[4] - (sol.sol(t)[1] ** 2 + sol.sol(t)[0] ** 2) * c2b / 8
    try:
        tS = brentq(f, math.log(1e3 / Mt0), tmax * 0.999)
    except ValueError:
        tanmap[str(tb)] = None; continue
    MSS = Mt0 * math.exp(tS)
    gY, g2, g3, yt = sol.sol(tS)[:4]; yb, yta = sm_yb(tS)
    sb, cb = tb / math.sqrt(1 + tb * tb), 1 / math.sqrt(1 + tb * tb)
    r = mssm(math.log(MSS), [math.sqrt(5 / 3) * gY, g2, g3, yt / sb, yb / cb, yta / cb])
    tanmap[str(tb)] = dict(M_SS=MSS, **r)
    print(f"(2) tan beta {tb:5.1f}: M_SS {MSS:.1e}; at M_23 {r['M23']:.1e}: c = y_t/g {r['c']:.3f} (finite SU(5) 1.265, SU(3)^3 1.333), y_b/y_tau {r['btau']:.2f}, y_t/y_b {r['tb']:.1f}")
res["tanbeta_map"] = tanmap

# ---- (1) SU(3)^3 in the tan beta = 1 closure: c = 4/3 vs window
c_now = tanmap["1.0"]["c"]
res["su33"] = dict(c=4 / 3, c_at_measured=c_now, Mt_shift_est=(4 / 3 - c_now) / 0.085)
print(f"(1) SU(3)^3 f^2 = (16/9) g^2: c = 1.333 vs {c_now:.3f} at the measured M_t -> needs M_t ~ +{(4 / 3 - c_now) / 0.085:.1f} GeV; and f_t = f_b needs tan beta ~ 50")

# ---- (3) kinetic rescue
S = np.array([[0, -1, 1], [-1, 0, -1], [1, -1, 0]], float); eps = 0.2
hits, tot, ex = 0, 0, None
for l in itertools.product(range(6), repeat=3):
    for r in itertools.product(range(6), repeat=3):
        Y = np.diag(eps ** np.array(l)) @ S @ np.diag(eps ** np.array(r))
        s = np.linalg.svd(Y, compute_uv=False); tot += 1
        if s[2] <= 0: continue
        if abs(math.log10(s[1] / s[0] * 290)) < 0.5 and abs(math.log10(s[2] / s[1] * 600)) < 0.5:
            hits += 1; ex = ex or dict(l=l, r=r, r21=s[1] / s[0], r32=s[2] / s[1])
sym = sum(1 for l in itertools.product(range(6), repeat=3)
          if (lambda s: s[2] > 0 and abs(math.log10(s[1] / s[0] * 290)) < 0.5 and abs(math.log10(s[2] / s[1] * 600)) < 0.5)(
              np.linalg.svd(np.diag(eps ** np.array(l)) @ S @ np.diag(eps ** np.array(l)), compute_uv=False)))
res["kinetic_rescue"] = dict(fraction=hits / tot, n_hits=hits, example=ex, symmetric_D_hits=sym)
print(f"(3) Y = D_L S D_R: {hits} of {tot} (l, r) choices give the up-type hierarchy ({hits / tot:.3%}); with D_L = D_R (symmetric) {sym}; example {ex}")

# ---- (4) GUT thresholds
dg = 1 / (2 * 37.1); dc_g = 1.265 * dg; dc_y = 1.265 * 0.01
res["gut_threshold"] = dict(dMt_from_gauge=dc_g / 0.085, dMt_from_yukawa=dc_y / 0.085, total=math.hypot(dc_g, dc_y) / 0.085)
print(f"(4) GUT thresholds: Delta alpha^-1 = 1 -> dM_t {dc_g / 0.085:.2f} GeV; 1% on y_t -> {dc_y / 0.085:.2f}; combined +-{math.hypot(dc_g, dc_y) / 0.085:.2f} GeV")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12951_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12951_round.json")
