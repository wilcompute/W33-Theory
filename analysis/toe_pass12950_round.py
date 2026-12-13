"""Pass 12950 (Claude track): can intermediate vectorlike states fix the finite-unification closure (Passes 12948-12949) - alpha_1 off by -5 at M_23 and
 y_b/y_tau = 0.71 at M_X - while keeping M_t ~ 172.7?
 Running: SM two-loop to M_SS = mu0(M_t); MSSM two-loop gauge + two-loop y_t, one-loop y_b, y_tau above; vectorlike chiral-superfield pairs add one-loop
 Delta b (GUT-normalised b1) above their mass M_V. Per pair: Q(3,2,1/6) (0.2, 3, 2); U(3,1,2/3) (1.6, 0, 1); D(3,1,-1/3) (0.4, 0, 1); L(1,2,1/2) (0.6, 1, 0);
 E(1,1,1) (1.2, 0, 0). Completion A's PQ-assisted unification content = D + 2 Q.
 Targets: |alpha_1^-1 - alpha_23^-1| at M_23 < 1 (GUT thresholds absorb the rest), |y_b/y_tau - 1| < 0.1 at M_23, alpha^-1 > 5 (perturbative); then the closure
 g_t^2 = (8/5) g^2 at M_23 (g = g2 = g3) -> predicted M_t.
usage: py -3 analysis/toe_pass12950_round.py   (~10 min)"""
import io, contextlib, itertools, json, math, os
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
DB = dict(Q=np.array([0.2, 3, 2]), U=np.array([1.6, 0, 1]), D=np.array([0.4, 0, 1]), L=np.array([0.6, 1, 0]), E=np.array([1.2, 0, 0]))
k = 1 / (16 * math.pi ** 2)
cache = {}
def low(Mt, a_s=0.1180):
    key = (round(Mt, 4), a_s)
    if key in cache: return cache[key]
    MSS = mu0f(Mt, a3=a_s); sol, Mt0 = run(Mt, a3=a_s)
    tS = math.log(MSS / Mt0)
    def sm(t, v):
        yb, yta = v; gY, g2, g3, yt = sol.sol(t)[:4]
        Y2 = 3 * yt ** 2 + 3 * yb ** 2 + yta ** 2
        return [k * yb * (1.5 * (yb ** 2 - yt ** 2) + Y2 - 8 * g3 ** 2 - 9 / 4 * g2 ** 2 - 5 / 12 * gY ** 2), k * yta * (1.5 * yta ** 2 + Y2 - 9 / 4 * g2 ** 2 - 15 / 4 * gY ** 2)]
    s1 = solve_ivp(sm, (0, tS), [0.0156, 0.0100], rtol=1e-8)
    gY, g2, g3, yt = sol.sol(tS)[:4]
    r = (MSS, [math.sqrt(5 / 3) * gY, g2, g3, yt * math.sqrt(2), s1.y[0, -1] * math.sqrt(2), s1.y[1, -1] * math.sqrt(2)])
    cache[key] = r; return r
def evolve(Mt, content, MV, a_s=0.1180):
    MSS, v0 = low(Mt, a_s)
    db = sum((n * DB[x] for x, n in content.items()), np.zeros(3))
    def rhs(t, v):
        g = np.array(v[:3]); y, yb, yta = v[3:]; a = g ** 2
        bb = b_MS + (db if t > math.log(MV) else 0)
        dg = k * bb * g ** 3 + k * k * g ** 3 * (B_MS @ a) - k * k * g ** 3 * np.array([26 / 5, 6, 4]) * y * y
        g1s, g2s, g3s = a
        dy = k * y * (6 * y * y + yb * yb - 16 / 3 * g3s - 3 * g2s - 13 / 15 * g1s) + k * k * y * (-22 * y ** 4 + y * y * (16 * g3s + 6 * g2s + 6 / 5 * g1s)
             - 16 / 9 * g3s ** 2 + 8 * g3s * g2s + 136 / 45 * g3s * g1s + 15 / 2 * g2s ** 2 + g2s * g1s + 2743 / 450 * g1s ** 2)
        dyb = k * yb * (6 * yb * yb + y * y + yta * yta - 16 / 3 * g3s - 3 * g2s - 7 / 15 * g1s)
        dyt = k * yta * (4 * yta * yta + 3 * yb * yb - 3 * g2s - 9 / 5 * g1s)
        return list(dg) + [dy, dyb, dyt]
    s = solve_ivp(rhs, (math.log(MSS), math.log(1e19)), v0, rtol=1e-7, dense_output=True)
    ts = np.linspace(math.log(1e13), math.log(min(1e19, math.exp(s.t[-1]))), 2500); ys = s.sol(ts)
    ainv = 4 * math.pi / ys[:3] ** 2
    i = int(np.argmin(np.abs(ainv[1] - ainv[2])))
    return dict(M23=math.exp(ts[i]), a1mis=float(ainv[0, i] - ainv[1, i]), ainv23=float(ainv[1, i]), btau=float(ys[4, i] / ys[5, i]),
                c=float(ys[3, i] / ys[1, i]), minainv=float(ainv.min()), cross=abs(ainv[1, i] - ainv[2, i]) < 0.3)

base = evolve(172.71, {}, 3e10)
res["baseline"] = base
print(f"baseline (no extra states): M_23 {base['M23']:.1e}, alpha1 mismatch {base['a1mis']:+.2f}, y_b/y_tau {base['btau']:.2f}, c {base['c']:.3f}")
mu0v = low(172.71)[0]
A = evolve(172.71, {"D": 1, "Q": 2}, mu0v)
res["A_content"] = A
print(f"(1) A's PQ quarks D + 2Q at mu0: M_23 {A['M23']:.1e}, alpha1 mismatch {A['a1mis']:+.2f}, y_b/y_tau {A['btau']:.2f}, c {A['c']:.3f}, min alpha^-1 {A['minainv']:.1f}")

# ---- (2) scan
hits = []
for MV in (mu0v, 1e12, 1e14):
    for nQ, nU, nD, nL, nE in itertools.product(range(0, 3), range(0, 3), range(0, 3), range(0, 4), range(0, 4)):
        content = dict(Q=nQ, U=nU, D=nD, L=nL, E=nE)
        if sum(content.values()) == 0: continue
        r = evolve(172.71, content, MV)
        if r["cross"] and abs(r["a1mis"]) < 1.0 and abs(r["btau"] - 1) < 0.1 and r["minainv"] > 5:
            hits.append(dict(MV=MV, content=content, **r))
print(f"(2) configurations fixing alpha_1 (|mis| < 1) and b-tau (within 10%): {len(hits)}")
pred = []
for h in sorted(hits, key=lambda h: abs(h["btau"] - 1) + 0.1 * abs(h["a1mis"]))[:6]:
    f = lambda m: evolve(m, h["content"], h["MV"])["c"] - math.sqrt(8 / 5)
    try:
        mt = brentq(f, 171.3, 176.0, xtol=2e-3)
    except ValueError:
        mt = None
    h["Mt_pred"] = mt; pred.append(h)
    print(f"    M_V {h['MV']:.1e} {h['content']}: alpha1 mis {h['a1mis']:+.2f}, y_b/y_tau {h['btau']:.2f}, alpha^-1(M_23) {h['ainv23']:.1f} -> closure M_t = {mt}")
res["scan_hits"] = pred
res["n_hits"] = len(hits)
# diagnostic: spread of y_b/y_tau and alpha_1 mismatch over the whole scan (is b-tau fixed below M_SS?)
spread = []
for MV in (mu0v, 1e14):
    for nQ, nU, nD, nL, nE in itertools.product(range(0, 3), range(0, 3), range(0, 3), range(0, 4), range(0, 4)):
        content = dict(Q=nQ, U=nU, D=nD, L=nL, E=nE)
        r = evolve(172.71, content, MV)
        if r["cross"] and r["minainv"] > 5: spread.append((r["btau"], r["a1mis"]))
bt = [x[0] for x in spread]; am = [x[1] for x in spread]
res["scan_spread"] = dict(n=len(spread), btau_range=[min(bt), max(bt)], a1mis_range=[min(am), max(am)])
_, v0d = low(172.71)
res["btau_at_MSS"] = v0d[4] / v0d[5]
print(f"(2b) over {len(spread)} perturbative configurations: y_b/y_tau at M_23 spans {min(bt):.2f}-{max(bt):.2f}; alpha1 mismatch {min(am):+.1f} to {max(am):+.1f}; y_b/y_tau already {v0d[4] / v0d[5]:.2f} at M_SS")

# ---- (4) proton decay (dimension 6, order of magnitude): tau ~ 1.6e35 yr (M_X/1e16)^4 (0.04/alpha_X)^2
for lab, r in (("baseline", base), ("best hit", pred[0] if pred else None)):
    if r:
        a = 1 / r["ainv23"]; tau = 1.6e35 * (r["M23"] / 1e16) ** 4 * (0.04 / a) ** 2
        res[f"proton_{lab}"] = dict(M_X=r["M23"], alpha=a, tau_yr=tau)
        print(f"(4) {lab}: M_X {r['M23']:.1e}, alpha {a:.4f}: tau(p -> e+ pi0) ~ {tau:.1e} yr (Super-K 2.4e34, Hyper-K ~1e35)")
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12950_round.json"), "w"), indent=1, default=float)
print("wrote data/toe_pass12950_round.json")
