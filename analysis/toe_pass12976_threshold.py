"""Pass 12976, part 3: Higgs Parity with the published one-loop quartic threshold (Hall-Harigaya 1905.12722, eqs 51, 54, 59, 62; V = lambda |H|^4, v' = <H'>,
m_W' = g v'/sqrt2) in place of the +-3 y_t^4/8 pi^2 guess of Pass 12975, and with both GUT-threshold directions.
 (a) M_t from exact unification for the top's heavy partner in 54 or 45 of SO(10), versus r = x_Q/y_t;  (b) error budget;
 (c) inverse: v' from the measured M_t;  (d) the colour-centre orbifold: running slowed to 23/33 and 2/3 above 1/R;
 (e) perturbativity of the complete SO(10) heavy fermions that make the Yukawas, for kappa = 0 (real X) and kappa = 1/3 (Dirac X, quark and lepton X separate).
Units for gauge thresholds: Delta = shift in 2 pi/alpha."""
import json, math, os, io, contextlib
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
G = {"__name__": "x", "__file__": os.path.join(HERE, "toe_pass12975_higgs_parity.py")}
exec(open(G["__file__"], encoding="utf-8").read().split("\nres = {}")[0], G)
initial, beta_sm, OFF3, BETA, betas, LRw, SC = (G[k] for k in ("initial", "beta_sm", "OFF3", "BETA", "betas", "LRw", "SC"))
pi = math.pi; res = {}
def f54(r): return r ** 4 - math.log(r * r) + (r ** 6 - r ** 4 / 2) * math.log(1 - 1 / r ** 2)
def f45(r, s):
    q = s * math.sqrt(r * r - 1); return 5 / 12 + r ** 4 + r ** 4 * (-.5 + 2 * r * r + 2 * r * q) * math.log((r + q) / (2 * r)) - .5 * math.log(2 * r ** 3 * (r + q))
def lam_thr(gY, g, yt, f):
    W = 3 / (64 * pi ** 2) * g ** 4 * math.log(math.e * math.sqrt(2) / g); G2 = g * g + gY * gY
    Z = 3 / (256 * pi ** 2) * G2 ** 2 * (math.log(math.e ** 2 / (G2 / 2)) - math.log(g ** 4 / (g ** 4 - gY ** 4)))
    t = -3 / (8 * pi ** 2) * yt ** 4 * (math.log(math.e / yt) + f); return W, Z, t
_tr = {}
def traj(Mt, a3):
    k = (round(Mt, 7), a3)
    if k not in _tr: _tr[k] = solve_ivp(lambda t, y: beta_sm(*y), (0, 34), initial(Mt, a3=a3), rtol=1e-9, atol=1e-12, dense_output=True).sol
    return _tr[k]
def vprime(Mt, f, a3=.1180, on=True):
    s = traj(Mt, a3)
    def h(t):
        gY, g, g3, yt, lam = s(t); return lam - (sum(lam_thr(gY, g, yt, f(yt) if callable(f) else f)) if on else 0)
    ts = np.linspace(12, 33.5, 60); v = [h(t) for t in ts]
    for a, b, p, q in zip(ts, ts[1:], v, v[1:]):
        if p > 0 >= q: return brentq(h, a, b, xtol=1e-10)
    return None
b0, B0 = BETA["doublets"]; bG = np.array([0, -22 / 3, -22 / 3, -11]); bH = betas([1, 2, 2, 3], [], SC["doublets"])[0] - bG
def meet(Mt, t, a3=.1180, D=(0, 0, 0), LR=None):
    """D = (BL, 2, 3) thresholds in 2 pi/alpha at the meeting scale. Returns mismatch (2 pi/alpha), ln M_U, 2 pi/alpha_U.  LR = Lambda R for the orbifold."""
    s = traj(Mt, a3); g = s(t)[1]; tw = t + math.log(g / math.sqrt(2)); gY, g, g3, _, _ = s(tw); p = lambda x: 8 * pi ** 2 / x ** 2
    y = np.array([0, p(g), p(g), p(g3)]); y[0] = 5 / 2 * (3 / 5 * p(gY) - 3 / 5 * p(g) + 1 / 10)   # eq 16
    rhs = lambda u, y: -(b0 + B0 @ (1 / y) / 2)                                                     # d(2pi/alpha)/dlnmu ; bb alpha/4pi = bb/(2*(2pi/alpha))
    D = np.array([D[0], D[1], D[1], D[2]])
    if LR is None:
        ev = lambda u, y: (y[1] + D[1]) - (y[3] + D[3]); ev.terminal = True
        q = solve_ivp(rhs, (0, 30), y, rtol=1e-9, atol=1e-9, events=ev); e = q.y_events[0][0] + D; return e[0] - e[1], tw + q.t_events[0][0] + math.log(Mt - OFF3), e[1]
    bp = bG * 23 / 33 + bH * 2 / 3; lr = math.log(LR); dd = solve_ivp(rhs, (0, 30), y, rtol=1e-9, atol=1e-9, dense_output=True).sol
    F = lambda u: (dd(u) - bp * lr + D); u = brentq(lambda u: F(u)[1] - F(u)[3], 1, 17); e = F(u); return e[0] - e[1], tw + u + math.log(Mt - OFF3), e[1]
def predict(f, a3=.1180, D=(0, 0, 0), on=True, LR=None):
    def h(Mt): return meet(Mt, vprime(Mt, f, a3, on), a3, D, LR)[0]
    a, b = (171.0, 175.5) if LR is None else (172.2, 173.6)
    while vprime(b, f, a3, on) is None: b -= .1
    while vprime(a, f, a3, on) is None: a += .1
    m = brentq(h, a, b, xtol=1e-5); t = vprime(m, f, a3, on); _, lU, aU = meet(m, t, a3, D, LR); return dict(Mt=m, vp=math.exp(t) * (m - OFF3), M_U=math.exp(lU), alpha_U_inv=aU / 2 / pi)
show = lambda d: f"M_t {d['Mt']:.2f}  v' {d['vp']:.2e}  M_U {d['M_U']:.2e}  1/alpha_U {d['alpha_U_inv']:.1f}"
base = predict(0., on=False); res["no_threshold"] = base; print("lambda(v')=0 :", show(base))
mW = base["vp"] * .385; assert abs(math.log10(mW / 3.4e10)) < .05   # Pass 12975 found v_R = 3.4e10 for the gauge matching scale; that scale is m_W', not v'
s = traj(172.6, .118); t = vprime(172.6, 0.); gY, g, g3, yt, lam = s(t); W, Z, T = lam_thr(gY, g, yt, 0.)
res["pieces"] = dict(W=W, Z=Z, top_f0=T, total=W + Z + T, y_t=yt, g2=g, gY=gY); print("pieces of lambda(v') x 1e3: W' %.2f  Z' %.2f  top(f=0) %.2f  sum %.2f" % tuple(1e3 * x for x in (W, Z, T, W + Z + T)))
PDG, SP = 172.60, .27; cases = {}
for lab, f in [("54 r=%.2f" % r, f54(r)) for r in (1.1, 1.25, 1.5, 2, 4)] + [("45+ r=%.2f" % r, f45(r, 1)) for r in (1.01, 1.2, 1.5, 3)] + [("45- r=%.2f" % r, f45(r, -1)) for r in (1.01, 1.2, 1.5)]:
    d = predict(f); d["f"] = f; cases[lab] = d; print(f"  {lab}: f {f:+.2f}  {show(d)}")
res["cases"] = cases
# (b) error budget around f = 0
c = predict(0.); bud = dict(alpha_s_0009=predict(0., a3=.1189)["Mt"] - c["Mt"])
for n, D in (("BL", (1, 0, 0)), ("2", (0, 1, 0)), ("3", (0, 0, 1))): bud["Delta_" + n + "=1"] = predict(0., D=D)["Mt"] - c["Mt"]
bud["gut_rms_for_unit_Delta"] = math.sqrt(sum(bud[k] ** 2 for k in list(bud) if k.startswith("Delta")))
bud["SM matching (theory, M_t units)"] = .15; bud["sigma"] = math.sqrt(bud["alpha_s_0009"] ** 2 + bud["gut_rms_for_unit_Delta"] ** 2 + .15 ** 2); res["budget"] = bud; print("budget", {k: round(v, 3) for k, v in bud.items()})
sg = math.hypot(bud["sigma"], SP)
for k, d in cases.items(): d["pull"] = (d["Mt"] - PDG) / sg
res["pulls"] = {k: round(d["pull"], 2) for k, d in cases.items()}; print("pulls vs PDG 2026:", res["pulls"])
# (c) inverse
inv = {}
for lab, f in (("54 r=1.5", f54(1.5)), ("45 r=1.01", f45(1.01, 1))):
    inv[lab] = {str(m): (math.exp(vprime(m, f)) * (m - OFF3) if vprime(m, f) else None) for m in (172.33, 172.60, 172.87)}
res["vprime_from_Mt"] = inv; print("v' from measured M_t:", inv)
# (d) orbifold
res["orbifold"] = {str(L): predict(0., LR=L) for L in (1.001, 2, 4, 8)}; [d.update(M_c=d["M_U"], Lambda=d["M_U"] * float(L)) for L, d in res["orbifold"].items()]; [print(f"  Lambda R = {L}: M_t {d['Mt']:.2f}  1/R {d['M_c']:.2e}  meeting scale Lambda {d['Lambda']:.2e}") for L, d in res["orbifold"].items()]
# (e) perturbativity, one loop; Yukawas at ~1e11 GeV; M_X = x^2 v'/y with x = 1 (the heaviest, least costly choice)
Yu, Yd, Ye = (3e-6, 1.5e-3, .5), (6e-6, 1.2e-4, 6.5e-3), (2.8e-6, 6e-4, 1e-2); TR = {"10": 1, "45": 8, "54": 12}; vp, MU, avail = c["vp"], c["M_U"], 2 * pi * c["alpha_U_inv"]
def load(up, kappa, x=1.0):
    L = lambda y: max(0, math.log(MU * y / (x * x * vp))); n = 2 if kappa else 1
    u = sum(2 / 3 * TR[r] * n * L(y) for r, y in zip(up, Yu)); d = sum(2 / 3 * n * L(y) for y in Yd); e = sum(2 / 3 * L(y) for y in Ye) if kappa else 0.
    return u + d + e
per = {}
for kap in (0, 1):
    for up in (("54",) * 3, ("45",) * 3, ("45", "45", "54"), ("54", "54", "45")):
        l = load(up, kap); rem = avail - l; per[f"kappa={'1/3' if kap else '0'} up X (u,c,t) = {up}"] = dict(load=l, available=avail, alpha_U=2 * pi / rem if rem > 0 else None)
res["perturbativity"] = per; [print(f"  {k}: used {v['load']:.0f} of {v['available']:.0f}; alpha_U = {v['alpha_U'] and round(v['alpha_U'], 3)}") for k, v in per.items()]
xmin = {}
for kap in (0, 1):
    for up in (("54",) * 3, ("45",) * 3, ("45", "45", "54")):
        g_ = lambda lx: avail - load(up, kap, math.exp(lx)) - 2 * pi      # alpha_U = 1
        try: xmin[f"kappa={'1/3' if kap else '0'} {up}"] = math.exp(brentq(g_, -3, 4))
        except ValueError: xmin[f"kappa={'1/3' if kap else '0'} {up}"] = None
res["min_coupling_x_for_perturbative_U"] = xmin; print("smallest common x keeping alpha_U < 1:", xmin)
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12976_threshold.json"), "w"), indent=1, default=float)
