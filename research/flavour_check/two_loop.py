"""Pass 13103: the singlet-only fit with (a) two-loop gauge running including all partner thresholds, (b) two-loop QCD anomalous dimension of masses and couplings,
(c) an SU(4) stage above the leptoquark mass 1e14 GeV acting on D and lepton partners.  x_u = gauge coupling at 3e16 GeV.  Two-loop Yukawa terms are not included."""
import json, math, os, time
import numpy as np
from multiprocessing import Pool
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); S0 = open(os.path.join(HERE, "u_only.py"), encoding="utf8").read().split('exec(compile(SRC')[0]; exec(compile(S0, os.path.join(HERE, "u_only.py"), "exec"), globals())
for old, new in (("def gauge(t):\n", "def gauge(t):\n        if TAB is not None: return tuple(TAB(t))\n"), ("; gM = 6 * (", "; gM = g2l + 6 * ("), ("; gC = 6 * ", "; gC = g2l + 6 * "),
                 ("            gX = 3 * (", "            g2l = TL * (C3[f] > 0) * 2 * (202 / 3 - 20 / 9 * NF(t)) * a3**2 / P16; gX = g2l + 3 * ("),
                 ("            out += [((A @ X", "            if PS and t > math.log(1e14) and f != 'u': cd = 2.5 * a3 if f == 'd' else 1.5 * a2; gX = 3 * (15 / 8 * a3 + .75 * a2 + cd); gM = 6 * cd\n            out += [((A @ X")):
    assert SRC.count(old) == 1, (SRC.count(old), old); SRC = SRC.replace(old, new)
TAB, TL, PS, NF = None, 0., False, lambda t: 6
exec(compile(SRC, os.path.abspath(__file__), "exec"), globals())
def beta(F, S, U1=()):
    """F: Weyl fermions, S: complex scalars, each (multiplicity, [N of SU(N) factors], {factor: C2}, {factor: Dynkin index}).  Returns b_i and b_ij, d g_i/dt = b_i g_i^3/16pi^2 + g_i^3 b_ij g_j^2/(16pi^2)^2"""
    n = len(U1); b = np.zeros(n); B = np.zeros((n, n)); C2 = np.array(U1, float); b -= 11 / 3 * C2; B -= np.diag(34 / 3 * C2**2)
    for L, one, two, ad in ((F, 2 / 3, 2, 10 / 3), (S, 1 / 3, 4, 2 / 3)):
        for m, c, s in L:
            c, s = np.array(c, float), m * np.array(s, float); b += one * s; B += two * np.outer(s, c) + np.diag(ad * C2 * s)
    return b, B
def rep(m, n3, l, r, x):
    d = n3 * (2 if l else 1) * (2 if r else 1); c = [4 / 3 * (n3 == 3), .75 * l, .75 * r, x * x]; s = [.5 * d / 3 * (n3 == 3), .5 * d / 2 * l, .5 * d / 2 * r, d * x * x]; return (m, c, s)
LR = ([rep(3, 3, 1, 0, 1 / 6), rep(3, 3, 0, 1, 1 / 6), rep(3, 1, 1, 0, .5), rep(3, 1, 0, 1, .5)], [rep(1, 1, 1, 0, .5), rep(1, 1, 0, 1, .5)]); PART = dict(u=rep(2, 3, 0, 0, 2 / 3), d=rep(2, 3, 0, 0, 1 / 3), e=rep(1, 1, 1, 1, 0.))
def table(two=True):
    th = min(json.load(open(os.path.join(HERE, "u_only.json"))), key=lambda q: q[0])[1]["th"]; T = sorted((math.log(max(m, VP)), f) for f in th for m in th[f]); y = np.array([G["g3"]**2, G["g2"]**2, G["g2"]**2, 1 / (1 / G["gY"]**2 - 1 / G["g2"]**2)]); t = math.log(VP); F = list(LR[0]); ts, ys = [t], [y]
    for a, f in T + [(math.log(1.2e17), None)]:
        a = min(a, math.log(1.2e17))
        if a > t + 1e-9:
            b, B = beta(F, LR[1], (3, 2, 2, 0)); s = solve_ivp(lambda t, g: 2 * g * g / P16 * (b + two * (B @ g) / P16), (t, a), y, t_eval=np.linspace(t, a, 12), rtol=1e-9); ts += list(s.t[1:]); ys += list(s.y.T[1:]); y, t = s.y[:, -1], a
        if f: F.append(PART[f])
    ts, ys = np.array(ts), np.array(ys); cnt = np.array([sum(a <= u for a, f in T if f != "e") for u in ts]); return (lambda u: (np.interp(u, ts, ys[:, 0]), np.interp(u, ts, ys[:, 1]), np.interp(u, ts, ys[:, 3]))), (lambda u: 6 + sum(a <= u for a, f in T if f != "e"))
def job(q):
    global TAB, TL, PS, NF
    name, xu, tag, sp = q; TAB, TL, PS, NF = None, 0., False, lambda t: 6
    if name != "one": TAB, NF = table(name != "thr")
    TL = float(name in ("two", "twoPS")); PS = name in ("PS", "twoPS"); o = next(o for c, o in json.load(open(os.path.join(HERE, "u_only.json"))) if o["xu"] == .6 and o["sp"] == sp); p = np.array(o["p"]); s = np.array([.1, .1, .1, .003, .003, .006, .02, .1, .1, .05]); idx = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] if tag != "2pi" else [0, 3, 4, 5, 6, 7, 8, 9]
    if tag == "first": idx.remove(1)
    t0 = time.time()
    def full(z):
        a = p.copy(); a[idx] = z
        if tag == "2pi": a[1], a[2] = a[0] - 2 * math.pi, a[0] - 4 * math.pi
        if tag == "first": a[1] = a[0] - 2 * math.pi
        return a
    def f(z):
        if time.time() - t0 > 100: return np.full(13, 1e3)
        try: v = residuals(full(z), xu, sp)
        except Exception: return np.full(13, 1e3)
        return v if np.isfinite(v).all() else np.full(13, 1e3)
    b = least_squares(f, p[idx], x_scale=s[idx], diff_step=1e-5, max_nfev=40); a = full(b.x); C = np.linalg.pinv(b.jac.T @ b.jac, rcond=1e-12); V = residuals(a, xu, sp, detail=True)[1]; return dict(run=name, xu=xu, tag=tag, sign=sp, chi2=2 * b.cost, steps=[a[0] - a[1], a[1] - a[2]], k=math.exp(a[8]), k_err=math.sqrt(C[idx.index(8), idx.index(8)]), xe_xd=math.exp(-a[8] / 2), xd=math.exp(a[9]), r=math.exp(a[7]), mu=sh(a[3]), a=sh(a[4:7]).tolist(), gamma=gamma(V))
if __name__ == "__main__":
    sm = beta([(3, [4/3, .75, 1/60], [1, 1.5, .1]), (3, [4/3, 0, 4/15], [.5, 0, .8]), (3, [4/3, 0, 1/15], [.5, 0, .2]), (3, [0, .75, 3/20], [0, .5, .3]), (3, [0, 0, .6], [0, 0, .6])], [(1, [0, .75, 3/20], [0, .5, .3])], (3, 2, 0)); print("SM check (-7,-19/6,41/10; -26,9/2,11/10; 12,35/6,9/10; 44/5,27/10,199/50):", sm[0].round(4), sm[1].round(4).tolist())
    g = {}
    for n in ("thr", "two"): T = table(n == "two")[0](math.log(3e16)); g[n] = [math.sqrt(T[1]), math.sqrt(T[0])]
    g["one"] = json.load(open(os.path.join(HERE, "gauge_xu.json")))["g"]; g["PS"], g["twoPS"] = g["thr"], g["two"]; print("g2, g3 at 3e16:", g)
    Q = [(n, sum(g[n]) / 2, "", -1) for n in ("one", "thr", "two", "PS", "twoPS")] + [("two", x, t, -1) for t in ("2pi", "first") for x in g["two"]] + [("two", x, "", -1) for x in g["two"]] + [("two", sum(g["two"]) / 2, "", 1)]
    with Pool(8) as P: O = P.map(job, Q, chunksize=1)
    for o in O: print({k: (np.round(v, 5).tolist() if isinstance(v, (list, float)) else v) for k, v in o.items()})
    json.dump(dict(sm=[sm[0].tolist(), sm[1].tolist()], g=g, runs=O), open(os.path.join(HERE, "two_loop.json"), "w"), indent=1, default=float)
