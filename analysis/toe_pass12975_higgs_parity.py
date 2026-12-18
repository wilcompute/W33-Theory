"""Pass 12975, part 2: Higgs Parity (Hall-Harigaya 1803.08119) at the quartic zero.  SU(3)xSU(2)_LxSU(2)_RxU(1)_{B-L} with exact parity, Higgs
content H_L(1,2,1,+-1) + H_R(1,1,2,+-1) only; H_R breaks parity at v_R where lambda = 0 at tree level, so v_R = mu0(M_t).
Matching at v_R: g_R = g_L, alpha_1^-1 = 3/5 alpha_R^-1 + 2/5 alpha_BL^-1 (GUT normalised; one-loop MSbar -> DRbar constants neglected).
Two-loop gauge running, generic Machacek-Vaughn coefficients (checked on the SM), Yukawa two-loop terms neglected above v_R.
 (a) at v_R = mu0: where alpha_2 = alpha_3 (U) and alpha_BL = alpha_3 (quark-lepton, PS), and the mismatch at U.
 (b) inverse: demand exact unification -> v_R -> M_t with no free parameter; compare PDG 2026 172.60 +- 0.27.
Contents: 'doublets' (Higgs Parity) and, as a control, 'triplets' (bidoublet + Delta_L + Delta_R; the content of corpus Passes 12783-12790)."""
import json, math, os
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G85 = {"__name__": "x", "__file__": os.path.join(HERE, "toe_pass12685_intermediate_scale_suite.py")}
exec(open(G85["__file__"], encoding="utf-8").read().split("res = {}")[0], G85)
initial, beta_sm, mu0f, OFF3 = G85["initial"], G85["beta_sm"], G85["mu0"], G85["OFF3"]
init = lambda Mt, a3=0.1180: initial(Mt, a3=a3)
CG = {3: 3.0, 2: 2.0, 1: 0.0}
def betas(groups, weyl, scal):
    """groups: list of N (1 = U(1)); reps: (mult, [dims], charge^2 in GUT norm); complex scalars (half weight via mult for real)."""
    n = len(groups); b = np.zeros(n); bb = np.zeros((n, n))
    S = lambda g, d: 0.0 if d == 1 else (0.5 if d == g else 2.0)      # fundamentals, SU(2) triplet
    C = lambda g, d: 0.0 if d == 1 else (((g * g - 1) / (2 * g)) if d == g else 2.0)
    for i, g in enumerate(groups):
        b[i] -= 11 / 3 * CG[g]; bb[i, i] -= 34 / 3 * CG[g] ** 2
    for reps, k1, k2 in ((weyl, 2 / 3, (10 / 3, 2)), (scal, 1 / 3, (2 / 3, 4))):
        for m, d, q2 in reps:
            dim = np.prod(d)
            for i, g in enumerate(groups):
                Si = m * (dim * q2 if g == 1 else S(g, d[i]) * dim / d[i])
                b[i] += k1 * Si; bb[i, i] += k2[0] * CG[g] * Si
                for j, h in enumerate(groups): bb[i, j] += k2[1] * Si * (q2 if h == 1 else C(h, d[j]))
    return b, bb
q1 = lambda y: 3 / 5 * y * y
SMw = [(3, (1, 2, 3), q1(1 / 6)), (3, (1, 1, 3), q1(2 / 3)), (3, (1, 1, 3), q1(1 / 3)), (3, (1, 2, 1), q1(.5)), (3, (1, 1, 1), q1(1))]
b, bb = betas([1, 2, 3], SMw, [(1, (1, 2, 1), q1(.5))])
assert np.allclose(b, [41 / 10, -19 / 6, -7]) and np.allclose(bb, [[199 / 50, 27 / 10, 44 / 5], [9 / 10, 35 / 6, 12], [11 / 10, 9 / 2, -26]])
qBL = lambda x: 3 / 8 * x * x
LRw = [(3, (1, 2, 1, 3), qBL(1 / 3)), (3, (1, 1, 2, 3), qBL(1 / 3)), (3, (1, 2, 1, 1), qBL(1)), (3, (1, 1, 2, 1), qBL(1))]  # (BL, L, R, 3)
SC = {"doublets": [(1, (1, 2, 1, 1), qBL(1)), (1, (1, 1, 2, 1), qBL(1))],
      "triplets": [(1, (1, 2, 2, 1), 0.0), (1, (1, 3, 1, 1), qBL(2)), (1, (1, 1, 3, 1), qBL(2))]}
BETA = {c: betas([1, 2, 2, 3], LRw, s) for c, s in SC.items()}
def solve_mt(h):
    f1, f2 = h(172.5), h(172.9); m = 172.5 - f1 * .4 / (f2 - f1)
    for _ in range(3): d = 0.02; s = (h(m + d) - h(m - d)) / (2 * d); m -= h(m) / s
    return m, None, s
_cache = {}
def mu0c(Mt, a3=0.1180):
    """first zero of lambda from one trajectory (same initial/beta_sm as Pass 12685; cross-checked against mu0f below)."""
    k = (round(Mt, 6), a3)
    if k not in _cache:
        M0 = Mt - OFF3; ev = lambda t, y: y[4]; ev.terminal = True
        s = solve_ivp(lambda t, y: beta_sm(*y), (0, 36), init(Mt, a3), rtol=1e-9, atol=1e-12, events=ev); _cache[k] = M0 * math.exp(s.t_events[0][0])
    return _cache[k]
def sm_at(Mt, mu, a3=0.1180):
    M0 = Mt - OFF3; s = solve_ivp(lambda t, y: beta_sm(*y), (0, math.log(mu / M0)), init(Mt, a3), rtol=1e-9, atol=1e-12); gY, g2, g3, yt, lam = s.y[:, -1]
    al = lambda g: 4 * math.pi / g ** 2
    return np.array([3 / 5 * al(gY), al(g2), al(g3)]), yt, lam
def up(content, Mt, vR, tmax=20.0, a3=0.1180):
    (a1, a2, a3), _, _ = sm_at(Mt, vR, a3); aBL = (a1 - 3 / 5 * a2) * 5 / 2; b, bb = BETA[content]
    f = lambda t, y: -(b + bb @ (1 / y) / (4 * math.pi)) / (2 * math.pi)
    ev23 = lambda t, y: y[1] - y[3]; evBL = lambda t, y: y[0] - y[3]
    s = solve_ivp(f, (0, tmax), [aBL, a2, a2, a3], rtol=1e-9, events=(ev23, evBL), dense_output=True)
    U = (s.t_events[0][0], s.y_events[0][0]) if len(s.t_events[0]) else None; P = (s.t_events[1][0], s.y_events[1][0]) if len(s.t_events[1]) else None
    return dict(alpha_BL_inv_vR=float(aBL), alpha_2_inv_vR=float(a2), alpha_3_inv_vR=float(a3),
                M_U=vR * math.exp(U[0]) if U else None, alpha_U_inv=float(U[1][1]) if U else None, mismatch_BL_at_U=float(U[1][0] - U[1][1]) if U else None,
                M_PS=vR * math.exp(P[0]) if P else None, alpha_2_minus_alpha_4_inv_at_PS=float(P[1][1] - P[1][3]) if P else None)
res = {}
assert abs(math.log10(mu0c(172.60) / mu0f(172.60))) < 2e-3, (mu0c(172.60), mu0f(172.60))
TAU = lambda M, a: 5e36 * (M / 1.9e16) ** 4 * (a / 37.3) ** 2   # scaled from Pass 12950, e+ pi0 gauge-boson exchange
for c in SC:
    print("==", c, "b =", BETA[c][0].round(4).tolist()); res[c] = dict(b=BETA[c][0].tolist(), at_mu0={})
    for Mt in (172.33, 172.60, 172.87):
        z = mu0c(Mt); r = up(c, Mt, z); r["v_R"] = z; res[c]["at_mu0"][str(Mt)] = r
        print(f" M_t {Mt}: v_R {z:.2e} M_U {r['M_U']:.2e} mismatch {r['mismatch_BL_at_U']:+.2f} | M_PS {r['M_PS']:.2e} a2-a4 {r['alpha_2_minus_alpha_4_inv_at_PS']:+.2f}")
    h = lambda Mt: up(c, Mt, mu0c(Mt))["mismatch_BL_at_U"]
    m, r, slope = solve_mt(h); r = up(c, m, mu0c(m))
    res[c]["predicted_Mt"] = dict(Mt=m, v_R=mu0c(m), M_U=r["M_U"], alpha_U_inv=r["alpha_U_inv"], tau_p=TAU(r["M_U"], r["alpha_U_inv"]),
                                  dMt_per_unit_threshold=1 / abs(slope), excluded_by_SuperK=TAU(r["M_U"], r["alpha_U_inv"]) < 2.4e34)
    print("  exact unification predicts", {k: (f"{v:.3e}" if abs(v) > 1e4 else round(v, 3)) for k, v in res[c]["predicted_Mt"].items()}, flush=True)
# ---- error budget for the Higgs Parity (doublet) content
c = "doublets"; base = res[c]["predicted_Mt"]["Mt"]; bud = {}
for da in (-0.0009, 0.0009):
    h = lambda Mt: up(c, Mt, mu0c(Mt, a3=0.1180 + da), a3=0.1180 + da)["mismatch_BL_at_U"]; bud[f"alpha_s {da:+.4f}"] = solve_mt(h)[0] - base
(_, yt, _) = sm_at(172.6, mu0c(172.6)); bud["y_t(mu0)"] = yt
dl = 3 * yt ** 4 / (8 * math.pi ** 2)                     # size of the one-loop top threshold in lambda(v_R), O(1) coefficient
bud["lambda threshold +-3 y_t^4/8pi^2 -> dM_t"] = dl / 0.0059   # |d lambda(mu0)/d M_t| = 0.0059 per GeV (Pass 12968)
bud["GUT threshold +-1 in alpha^-1 -> dM_t"] = res[c]["predicted_Mt"]["dMt_per_unit_threshold"]
# top partner T + T^c (3,1,1,B-L = 4/3) light down to v_R all the way (incomplete multiplet), versus a complete SO(10) 10 (no one-loop shift)
keep = BETA[c]; w = LRw + [(2, (1, 1, 1, 3), qBL(4 / 3))]; BETA[c] = betas([1, 2, 2, 3], w, SC[c])
h = lambda Mt: up(c, Mt, mu0c(Mt))["mismatch_BL_at_U"]; r_ = up(c, 172.6, mu0c(172.6)); bud["incomplete singlet top partner at v_R (b = %s)" % BETA[c][0].round(2).tolist()] = ("alpha_2 = alpha_3 not reached below 2e19 GeV: unification lost" if r_["M_U"] is None else r_["mismatch_BL_at_U"])
w = LRw + [(1, (1, 2, 2, 1), 0.0), (2, (1, 1, 1, 3), qBL(2 / 3))]; BETA[c] = betas([1, 2, 2, 3], w, SC[c])
bud["complete SO(10) 10 of fermions at v_R -> dM_t"] = solve_mt(h)[0] - base; BETA[c] = keep
tot = math.sqrt(bud["alpha_s +0.0009"] ** 2 + bud["lambda threshold +-3 y_t^4/8pi^2 -> dM_t"] ** 2 + bud["GUT threshold +-1 in alpha^-1 -> dM_t"] ** 2)
bud["total sigma(M_t) without incomplete multiplets"] = tot; bud["pull vs PDG 2026"] = (base - 172.60) / math.hypot(tot, 0.27)
lo, hi = math.log10(mu0c(172.87)), math.log10(mu0c(172.33)); half = (hi - lo) / 2
bud["chance: |log10 v_R(couplings) - log10 mu0| this small, v_R log-uniform 1e3-3e16"] = 2 * max(half, abs(math.log10(res[c]["predicted_Mt"]["v_R"] / mu0c(172.60)))) / 13.5
res["error_budget"] = bud; print(json.dumps(bud, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12975_higgs_parity.json"), "w"), indent=1, default=float)
