r"""Pass 12773 (4): copy-resolved portal running.  The 48 light scalars of the W33 benchmark (Pass 12768 RG system) split into the two
78-overlap classes of the (3,2,1/6) copies: class a (two copies, 32 scalars, kappa_a = lambda_1 - 5/6 lambda_78) and class b (one copy,
16 scalars, kappa_b = lambda_1 + 7/6 lambda_78 + lambda_x/4).  Each kappa_c runs with its own beta function (Pass 12768 bkap), and
beta_lambda_H gets (32 kappa_a^2 + 16 kappa_b^2) / (32 pi^2) above M1.  Floor shift of the top-partner coupling y' at 1.74 TeV vs the
kappa = 0 reference, on a (kappa_a(M_GUT), Delta = kappa_b - kappa_a) grid; profile over kappa_a; compare with the Pass 12772 per-copy
average (2 f(kappa_a) + f(kappa_b)) / 3.
usage: py -3 analysis/explore_pass12773_portal.py"""
import json, math, os, io, contextlib, time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
src = open(os.path.join(HERE, "explore_pass12768_round.py"), encoding="utf-8").read()
sec = src.split("# ---------------------------------------------------------------- (3) portal boundary conditions")[1].split("f_ref =")[0]
G = dict(__file__=os.path.join(HERE, "explore_pass12768_round.py"), HERE=HERE, ROOT=ROOT, os=os, math=math, np=np, io=io, contextlib=contextlib, json=json)
exec(sec, G)
start_state, beta_vl, bkap, kappa_at, K, M1, M2, MGUT, db1, db2, kw = (G[k] for k in ("start_state", "beta_vl", "bkap", "kappa_at", "K", "M1", "M2", "MGUT", "db1", "db2", "kw"))
f_ref = json.load(open(os.path.join(ROOT, "data", "explore_pass12761_round.json")))["w33_floor"]["rows"][0]["floor"]


def rhs2_factory(Mt0):
    t1, t2 = math.log(M1 / Mt0), math.log(M2 / Mt0)
    def rhs(t, y):
        b = list(beta_vl(*y[:6])) + [0.0, 0.0]
        if t > t1:
            b[0] += K * db1["Y"] * y[0] ** 3; b[1] += K * db1["two"] * y[1] ** 3; b[2] += K * db1["three"] * y[2] ** 3
            b[4] += (32 * y[6] ** 2 + 16 * y[7] ** 2) / (32 * math.pi ** 2)
            b[6] = bkap(list(y[:6]) + [y[6]]); b[7] = bkap(list(y[:6]) + [y[7]])
        if t > t2:
            b[0] += K * db2["Y"] * y[0] ** 3; b[1] += K * db2["two"] * y[1] ** 3; b[2] += K * db2["three"] * y[2] ** 3
        return b
    return rhs


def lam2(yp, tgt, mvl, ka, kb):
    y, Mt0 = start_state(yp, mvl); rhs = rhs2_factory(Mt0)
    y1 = solve_ivp(rhs, (math.log(mvl / Mt0), math.log(M1 / Mt0)), list(y) + [0.0, 0.0], **kw).y[:, -1].copy()
    y1[6], y1[7] = ka, kb
    return solve_ivp(rhs, (math.log(M1 / Mt0), math.log(tgt / Mt0)), y1, **kw).y[:, -1][4]


def floor2(ka, kb, mvl=1740.0):
    ys = []
    for lg in (11, 12, 13):
        try:
            ys.append(brentq(lambda p_: lam2(p_, 10 ** lg, mvl, ka, kb), 0.05, 1.0, xtol=1e-5))
        except ValueError:
            pass
    return min(ys) if ys else None


kmap = {}
def kM1(kG):
    if kG not in kmap:
        kmap[kG] = brentq(lambda x: kappa_at(x, MGUT) - kG, -1.5, 1.5, xtol=1e-6)
    return kmap[kG]


R69 = json.load(open(os.path.join(ROOT, "data", "explore_pass12769_round.json")))["e6_portal"]["window"]["rows"]
fspl = CubicSpline([r["kappa_GUT"] for r in R69], [r["shift"] for r in R69])
out = {"grid": [], "profile": []}
t0 = time.time()
sanity = floor2(kM1(0.02), kM1(0.02)) - f_ref
print(f"sanity: equal kappa_GUT = 0.02 -> shift {sanity:.5f} (Pass 12769 table {float(fspl(0.02)):.5f})  ({time.time()-t0:.0f}s)", flush=True)
out["sanity_equal_kappa_0p02"] = dict(copy_resolved=sanity, pass12769=float(fspl(0.02)))
for D in np.round(np.arange(-0.12, 0.1201, 0.02), 3):
    D = float(D); best = None
    for ka in np.round(np.linspace(max(-0.04, -0.04 - D), min(0.09, 0.09 - D), 11), 4):
        ka = float(ka)
        kb = ka + D
        if not (-0.04 <= kb <= 0.09):
            continue
        f = floor2(kM1(ka), kM1(kb)); sh = (f - f_ref) if f else None
        approx = float((2 * fspl(ka) + fspl(kb)) / 3)
        out["grid"].append(dict(Delta=D, kappa_a=ka, kappa_b=kb, shift=sh, per_copy_average=approx))
        if sh is not None and (best is None or sh < best["shift"]):
            best = dict(Delta=D, kappa_a=ka, shift=sh, per_copy_average_at_same_point=approx)
    out["profile"].append(best)
    print(f"Delta = {D:+.2f}: min shift {best['shift']:.4f} at kappa_a = {best['kappa_a']:+.3f} (per-copy average there {best['per_copy_average_at_same_point']:.4f})  ({time.time()-t0:.0f}s)", flush=True)
D_ = np.array([p["Delta"] for p in out["profile"]]); S_ = np.array([p["shift"] for p in out["profile"]]); sp_ = CubicSpline(D_, S_)
def band(level):
    return [brentq(lambda d: sp_(d) - level, a, b) for a, b in zip(D_[:-1], D_[1:]) if (sp_(a) - level) * (sp_(b) - level) < 0]
out["band_1sigma"] = band(0.017); out["band_2sigma"] = band(0.034)
print(f"copy-resolved bands: 1 sigma {np.round(out['band_1sigma'], 4).tolist()}, 2 sigma {np.round(out['band_2sigma'], 4).tolist()}", flush=True)
json.dump(out, open(os.path.join(ROOT, "data", "explore_pass12773_portal.json"), "w"), indent=1)
