"""Pass 13006, part 1.  No-interference rule.  Fritzsch-Xing form V = R12(u) diag(e^-i phi,c,s) R12(d)^T:  |V12|^2 = s_u^2 c_d^2 c^2 + c_u^2 s_d^2 - 2 s_u c_u s_d c_d c cos(phi),  tan th_u = |V13/V23|, tan th_d = |V31/V32|.
 phi = 90 deg means the two paths 1->2 add as probabilities.  Quarks: is it true, against alpha = 90?  Leptons: the same rule fixes delta_CP.  Then a relation search over scale-invariant numbers with a random-number control."""
import itertools
from toe_pass13005_common import *
import toe_pass13000_audit as Au, toe_pass12999_triangle as T
sys.path.insert(0, os.path.join(ROOT, "research", "coherent_pencil_20261218")); from inverse import mixing
from scipy.optimize import least_squares
def phi(V):
    a = np.abs(V); tu, td = math.atan(a[0, 2] / a[1, 2]), math.atan(a[2, 0] / a[2, 1]); c = a[2, 2]; su, cu, sd, cd = math.sin(tu), math.cos(tu), math.sin(td), math.cos(td)
    return math.degrees(math.acos(np.clip((su**2 * cd**2 * c**2 + cu**2 * sd**2 - a[0, 1]**2) / (2 * su * cu * sd * cd * c), -1, 1)))
if __name__ == "__main__":
    out = {}; XS = [.001, .001, .0001, .05]; rng = np.random.default_rng(13006)
    def ckm(con=None):
        f = lambda p: np.r_[Au.ck(mixing(p[0], p[1], p[2], delta=p[3])), [] if con is None else con(mixing(p[0], p[1], p[2], delta=p[3]))]; b = min((least_squares(f, [.2252, .0446, .004, d], x_scale=XS) for d in (1., 1.15, 1.3)), key=lambda b: b.cost); return 2 * b.cost, b.x, np.linalg.pinv(b.jac.T @ b.jac)
    c0, p0, C0 = ckm(); S = [mixing(*p[:3], delta=p[3]) for p in rng.multivariate_normal(p0, C0, 4000)]; fs = np.array([phi(V) for V in S]); al = np.array([T.tri(V)[1] for V in S]); V0 = mixing(*p0[:3], delta=p0[3])
    for nm, g, sg in (("alpha", lambda V: T.tri(V)[1], al.std()), ("phi", phi, fs.std())):
        c, p, _ = ckm(lambda V: [(g(V) - 90) / .05]); out[nm] = dict(free=float(g(V0)), err=float(sg), dchi2=c - c0, bf=.5 * 360 / (math.sqrt(2 * math.pi) * sg) * math.exp(-(c - c0) / 2)); print(nm, out[nm])
    a = np.abs(V0); out["paths"] = dict(tu=float(a[0, 2] / a[1, 2]), td=float(a[2, 0] / a[2, 1]), Vus=float(a[0, 1])); print(out["paths"])
    xs = np.linspace(.43, .59, 1601); pr = np.interp(xs, [.43, .44, .45, .46, .47, .48, .49, .5, .512, .525, .54, .5475, .56, .57, .58, .59], [15, 9.3, 4.7, 1.9, .4, 0, .15, .7, 1., .75, .3, .3, 1.6, 4.5, 8.5, 15]); w = np.exp(-pr / 2); w /= w.sum(); n = 20000
    s12, s13, s23 = rng.normal(.3039, .0055, n), rng.normal(.0224, .00055, n), rng.choice(xs, n, p=w)
    def dl(s12, s13, s23, ph=90.):
        c13 = 1 - s13; tl = s13 / (c13 * s23); su = tl / (1 + tl); c2 = c13 * (1 - s23); U12 = s12 * c13; lo, hi = 0., 1.
        f = lambda x: su * (1 - x) * c2 + (1 - su) * x - 2 * math.cos(math.radians(ph)) * np.sqrt(np.maximum(su * (1 - su) * x * (1 - x) * c2, 0)) - U12
        lo = np.zeros_like(np.asarray(su)); hi = lo + 1
        for _ in range(60): m = (lo + hi) / 2; up = f(m) > 0; hi = np.where(up, m, hi); lo = np.where(up, lo, m)
        t1 = lo * (1 - c2); c12 = 1 - s12; c23 = 1 - s23; return (s12 * s23 + c12 * c23 * s13 - t1) / (2 * np.sqrt(s12 * c12 * s23 * c23 * s13))
    cd = dl(s12, s13, s23); d = 360 - np.degrees(np.arccos(np.clip(cd, -1, 1))); g = np.arange(360.); out["lepton"] = dict(delta=[float(np.median(d)), float(d.std())]); print("lepton delta from phi=90: %.1f +- %.1f (or mirror)" % tuple(out["lepton"]["delta"]))
    for tb in (False, True): L = np.exp(-np.array([ddelta(x, tb) for x in g]) / 2).mean(); b = np.mean([.5 * (math.exp(-ddelta(x, tb) / 2) + math.exp(-ddelta(360 - x, tb) / 2)) for x in d[:3000]]) / L; out["lepton"][f"bf_{tb}"] = float(b); out["lepton"][f"dchi2_{tb}"] = ddelta(float(np.median(d)), tb); print("  delta Bayes factor", tb, round(b, 2), "dchi2", out["lepton"][f"dchi2_{tb}"])
    ph = np.arange(0, 181, 1.); ch = [min(ddelta(360 - x), ddelta(x)) for x in np.degrees(np.arccos(np.clip([float(dl(.3039, .0224, .48, q)) for q in ph], -1, 1)))]; out["lepton"]["phi_allowed_1s"] = [float(q) for q, c in zip(ph, ch) if c < 1][:: max(1, len([c for c in ch if c < 1]) - 1)]; print("  lepton phi within 1 sigma", out["lepton"]["phi_allowed_1s"])
    # relation search, scale-invariant numbers only (1-2 sector and ratios); log errors
    tl = np.sqrt(s13 / ((1 - s13) * s23)); Q = dict(Vus=(a[0, 1], .003), tu=(a[0, 2] / a[1, 2], float(np.std([np.log(abs(V[0, 2] / V[1, 2])) for V in S]))), td=(a[2, 0] / a[2, 1], float(np.std([np.log(abs(V[2, 0] / V[2, 1])) for V in S]))), rd=(H.MR[2] ** -.5, .009), ru=(H.MR[0] ** -.5, .025), re=(H.LEP[0] ** -.5, 1e-4), tl=(float(np.median(tl)), float(np.std(np.log(tl)))), s13=(math.sqrt(.0224), .0123), rnu=(math.sqrt(7.49e-5 / 2.513e-3), .0145), Vcb=(a[1, 2] / Au.r0, .015))
    N = list(Q); v = np.log([Q[k][0] for k in N]); e = np.array([max(Q[k][1], .003) for k in N]); cs = {"1": 1, "r2": 2**.5, "r3": 3**.5, "2": 2, "3": 3}; CF = sorted({(s * math.log(c), k if s > 0 else "1/" + k) for k, c in cs.items() for s in (1, -1)}); CF = [c for c in CF if c[1] != "1/1"]
    def forms(v):
        R = []
        for i, j in itertools.combinations(range(len(N)), 2):
            for lc, nm in CF: R.append(((v[i] - v[j] - lc) / math.hypot(e[i], e[j]), math.hypot(e[i], e[j]), f"{N[i]} = {nm} {N[j]}"))
            for x, y in ((i, j), (j, i)): R.append(((v[x] - 2 * v[y]) / math.hypot(e[x], 2 * e[y]), math.hypot(e[x], 2 * e[y]), f"{N[x]} = {N[y]}^2"))
        for i in range(len(N)):
            for j, k in itertools.combinations([x for x in range(len(N)) if x != i], 2):
                q = math.exp(2 * v[j]) + math.exp(2 * v[k]); s = math.hypot(math.exp(2 * v[j]) * e[j], math.exp(2 * v[k]) * e[k]) / q; s = math.hypot(s, e[i]); R.append(((v[i] - .5 * math.log(q)) / s, s, f"{N[i]}^2 = {N[j]}^2 + {N[k]}^2"))
        return R
    sc = lambda R: sorted(((math.log(math.log(1e3) / (math.sqrt(2 * math.pi) * s)) - p * p / 2, p, nm) for p, s, nm in R), reverse=True); R = sc(forms(v)); print("numbers", {k: (round(Q[k][0], 4), round(Q[k][1], 4)) for k in N}); print(len(R), "formulas; best:"); [print("  ln BF %.2f pull %+.2f  %s" % r) for r in R[:14]]
    g = lambda R, t: sum(r[0] > t for r in R); ths = (2, 3, 3.5, 4); obs = [g(R, t) for t in ths]; lo, hi = math.log(.03), math.log(.3); ctl = np.array([[*(g(r, t) for t in ths), r[0][0]] for r in (sc(forms(rng.uniform(lo, hi, len(N)))) for _ in range(2000))]); out["search"] = dict(n=len(R), best=[(float(x[0]), float(x[1]), x[2]) for x in R[:14]], thresholds=ths, observed=obs, control_mean=ctl[:, :4].mean(0).tolist(), p=[float((ctl[:, i] >= o).mean()) for i, o in enumerate(obs)], p_best=float((ctl[:, 4] >= R[0][0]).mean())); print({k: out["search"][k] for k in ("observed", "control_mean", "p", "p_best")})
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13006_interference.json"), "w"), indent=1, default=float)
