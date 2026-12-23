"""Independent re-derivation of the flavour draft (manuscripts/flavour_note).  Imports nothing from this repository.
 1. One-loop Yukawa coefficients from component fields of SU(3) x SU(2)_L x SU(2)_R written by hand (no gamma matrices), with the Standard Model as known positive.
 2. Running with scipy's solve_ivp from L to v' through every partner threshold, and full tree-level mixing of the third family
    (U and Q partners both, c_Q on the light quark doublet, c_T on e^c).
 3. Fit from random starting points, inputs typed from arXiv:2510.01312 Table 2 at 10^12 GeV with the errors given there.
 4. Random test.    Usage: loops | fit | random n | freed"""
import sys, math, json, itertools
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
from multiprocessing import Pool
VP, L = 1e12, 3e16
INP = dict(u=(3.37e-6, .08e-6), d=(.75e-5, .01e-5), s=(1.50e-4, .02e-4), c=(1.71e-3, .03e-3), b=(.719e-2, .006e-2), t=(.5138, .0048), e=(2.7978e-6, 0), m=(5.8939e-4, 0), l=(1.0012e-2, 0))
CKM = dict(t12=(.22707, .00082), t23=(.04650, .00046), t13=(.00411, .00009), d=(1.139, .023)); G = dict(g3=.6052, g2=.55157, gY=.534498 * math.sqrt(.6))
# ---------- 1. loops ----------
SGN = 1.
class Fields:
    def __init__(s): s.n = 0; s.i = {}; s.t = []
    def add(s, name, *dims): s.i[name] = np.arange(s.n, s.n + int(np.prod(dims))).reshape(dims); s.n += int(np.prod(dims)); return s.i[name]
def loops(sm=False):
    eps = np.array([[0, 1.], [-1, 0]]); F = Fields(); sig = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1]).astype(complex)]; T = []   # (f1, f2, scalar doublet, comp, conj, value, tag)
    q = F.add("q", 3, 2)
    if sm:
        u, d = F.add("u", 3), F.add("d", 3)
        for a in range(3):
            for i in range(2):
                for j in range(2):
                    if eps[i, j]: T.append((q[a, i], u[a], 0, j, False, eps[i, j], "u"))
                T.append((q[a, i], d[a], 0, i, True, 1., "d"))
    else:
        qc, l, lc = F.add("qc", 3, 2), F.add("l", 2), F.add("lc", 2); D, Dc, Del = F.add("D", 3), F.add("Dc", 3), F.add("Del", 2, 2); U, Uc, Q, Qc, TL, TR, S0 = F.add("U", 3), F.add("Uc", 3), F.add("Q", 3, 2, 2), F.add("Qc", 3, 2, 2), F.add("TL", 3), F.add("TR", 3), F.add("S0", 1)
        xS = math.sqrt(3) / 2; xT = 1 / math.sqrt(2)
        for side, (f, g, h, o) in enumerate(((q, l, 0, 1), (qc, lc, 1, 0))):     # side 0: left doublets with H_L, partner coupling to H_R
            for i in range(2):
                for a in range(3):
                    T.append((f[a, i], (Dc if side == 0 else D)[a], h, i, True, 1., "d"))
                    for j in range(2):
                        if eps[i, j]: T.append((f[a, i], (Uc if side == 0 else U)[a], h, j, False, eps[i, j], "u"))
                        for k in range(2):
                            if eps[j, k]: T.append((f[a, i], (Qc[a, i, j] if side == 0 else Q[a, j, i]), o, k, False, eps[j, k], "u"))
                for k in range(2):
                    if side == 0: T.append((g[i], Del[i, k], o, k, True, 1., "d"))
                    else:      # Delta is real: the other doublet couples to the conjugate eps Delta eps; its sign relative to S0, T is fixed by SO(10) (invariants.py)
                        for a_ in range(2):
                            for b_ in range(2):
                                if eps[i, a_] * eps[k, b_]: T.append((g[i], Del[b_, a_], o, k, True, SGN * eps[i, a_] * eps[k, b_], "d"))
                for j in range(2):
                    if eps[i, j]: T.append((g[i], S0[0], h, j, False, xS * eps[i, j], "u"))
                    for A in range(3):
                        c = (sig[A] @ eps)[i, j]
                        if abs(c) > 0: T.append((g[i], (TL if side == 0 else TR)[A], h, j, False, xT * c, "u"))
    def Y(x): 
        out = np.zeros((8, F.n, F.n), complex)
        for f1, f2, h, c, cj, v, tag in T:
            for k, z in ((0, 1.), (1, -1j if cj else 1j)): out[4 * h + 2 * c + k, f1, f2] += x[tag] * v * z / math.sqrt(2); out[4 * h + 2 * c + k, f2, f1] += x[tag] * v * z / math.sqrt(2)
        return out
    def coef(row, block, tag):
        """coefficient of x_tag^2 in (doublet leg + vertex) for the coupling of field `row` to the partner fields `block`"""
        r = {}; Yt = Y({"u": float(tag == "u"), "d": float(tag == "d")}); Yb = Y(dict(u=1., d=1.))
        def vert(Ys):   # 2 Y^b Y^a+ Y^b projected on the tree coupling of type `tag`
            num = den = 0
            for a in range(8):
                t = Yt[a][row, block]
                if np.abs(t).any(): num += np.vdot(t, 2 * sum(b @ Ys[a].conj().T @ b for b in Ys)[row, block]); den += np.vdot(t, t)
            return (num / den).real
        for other in ("u", "d"):
            Yo = Y({"u": float(other == "u"), "d": float(other == "d")}); leg = .5 * sum(y.conj().T @ y for y in Yo)[row, row].real; r[other] = float(round(leg + (vert(Yt) if other == tag else vert(Yb) - vert(Yt)), 10))
        return r
    ids = lambda *n: np.concatenate([F.i[k].ravel() for k in n])
    if sm: return dict(T=round(np.trace(Y(dict(u=1., d=0.))[0].conj().T @ Y(dict(u=1., d=0.))[0]).real, 10), u=coef(F.i["q"][0, 0], ids("u"), "u"), d=coef(F.i["q"][0, 0], ids("d"), "d"))
    Yu, Yd = Y(dict(u=1., d=0.)), Y(dict(u=0., d=1.)); H = {t: round(np.trace(y[0].conj().T @ y[0]).real, 10) for t, y in (("u", Yu), ("d", Yd))}
    return dict(u_U=coef(F.i["q"][0, 0], ids("Uc"), "u"), u_Q=coef(F.i["q"][0, 0], ids("Qc"), "u"), d=coef(F.i["q"][0, 0], ids("Dc"), "d"), e=coef(F.i["l"][0], ids("Del"), "d"), higgs=H)
# ---------- 2. running ----------
P16 = 16 * math.pi**2
def cross(a): return np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0]])
def circ(a): return np.array([[0, a[2], a[1]], [a[2], 0, a[0]], [a[1], a[0], 0]])
CO = None
def run(MU, MD, ME, xu, xd):
    """returns light matrices C (without the direct correction), x at v', partner masses.  Order of states: X (3x3, columns = active partners in their mass basis) , C"""
    global CO
    CO = CO or loops(); k = {"u": {a: (CO["u_U"][a] + CO["u_Q"][a]) / 2 for a in "ud"}, "d": CO["d"], "e": CO["e"]}; hu, hd = CO["higgs"]["u"], CO["higgs"]["d"]; t0, tL = math.log(VP), math.log(L); st = {}
    for f, M, x in (("u", MU, xu), ("d", MD, xd), ("e", ME, xd)): st[f] = [x * np.eye(3, dtype=complex), M.astype(complex), np.zeros((3, 3), complex)]
    two = {"u": 2., "d": 1., "e": 1.}; x3 = {}; th = {f: [] for f in st}
    def drop(t):
        for f in st:
            X, M, C = st[f]
            while len(M):
                w, V = np.linalg.eigh(M); i = int(np.argmax(abs(w)))
                if math.log(abs(w[i])) < t - 1e-10: break
                v = X @ V[:, i]; C = C + two[f] * np.outer(v, v.conj()) / w[i]; x3[f] = np.linalg.norm(v); th[f].append(abs(w[i])); keep = np.delete(np.arange(len(w)), i); X, M = X @ V[:, keep], np.diag(w[keep]).astype(complex)
            st[f] = [X, M, C]
    def gauge(t):
        s = (t - t0) / (8 * math.pi**2); nu = 3; inv3 = 1 / G["g3"]**2 + 7 * s; inv2 = 1 / G["g2"]**2 + 19/6 * s; gx0 = 1 / G["gY"]**2 - 1 / G["g2"]**2; return 1 / inv3, 1 / inv2, 1 / (gx0 - 3 * s)
    def pack(): return np.concatenate([np.concatenate([a.ravel() for a in st[f]]) for f in st]) if st else None
    def unpack(y):
        o = {}; p = 0
        for f in st:
            n = len(st[f][1]); X = y[p:p + 3 * n].reshape(3, n); p += 3 * n; M = y[p:p + n * n].reshape(n, n); p += n * n; o[f] = [X, M, y[p:p + 9].reshape(3, 3)]; p += 9
        return o
    XQ = dict(u=1/6, d=1/6, e=-.5); XF = dict(u=2/3, d=-1/3, e=0.); C3 = dict(u=4/3, d=4/3, e=0.); C2F = dict(u=0., d=0., e=1.5)
    def rhs(t, y):
        o = unpack(y); a3, a2, aX = gauge(t); K = {f: o[f][0] @ o[f][0].conj().T for f in o}; T = hu * np.trace(K["u"]).real + hd * (np.trace(K["d"]).real * .6 + np.trace(K["e"]).real * .4); out = []
        for f in st:
            X, M, C = o[f]; A = k[f]["u"] * K["u"] + k[f]["d"] * K["d" if f != "e" else "e"]; q = X.conj().T @ X; base = 3 * C3[f] * 2 * a3
            gX = 3 * (2 * C3[f] * a3 + (.75 + (C2F[f])) * a2 + (XQ[f]**2 + XF[f]**2) * aX); gM = 6 * (C3[f] * a3 + C2F[f] * a2 + XF[f]**2 * aX); gC = 6 * C3[f] * a3 + 4.5 * a2 + 6 * (XQ[f]**2 + .25) * aX
            out += [((A @ X + X @ q + (T - gX) * X) / P16).ravel(), ((q @ M + M @ q - gM * M) / P16).ravel(), ((A @ C + C @ A + (2 * T - gC) * C) / P16).ravel()]
        return np.concatenate(out)
    t = tL; drop(t)
    while t > t0 + 1e-12:
        top = lambda: max([math.log(max(abs(np.linalg.eigvalsh(st[f][1])))) for f in st if len(st[f][1])] + [t0]); target = max(top(), t0)
        for _ in range(12):
            if abs(t - target) < 1e-9: break
            s = solve_ivp(rhs, (t, target), pack().astype(complex), method="RK45", rtol=1e-7, atol=1e-30); new = unpack(s.y[:, -1]); t = target
            for f in st: st[f] = new[f]
            target = max(top(), t0)
        drop(t - 1e-8)
        if t <= t0 + 1e-9: break
    for f in st:
        X, M, C = st[f]
        if len(M): x3[f] = math.sqrt(np.linalg.eigvalsh(X @ X.conj().T).max()); C = C + two[f] * X @ np.linalg.inv(M) @ X.conj().T; th[f] += sorted(abs(np.linalg.eigvalsh(M)))[::-1]
        st[f][2] = C * VP
    return {f: st[f][2] for f in st}, x3, th
def light(Cu, Cd, Ce, x3, ct=True):
    """physical Yukawas and CKM with direct third families"""
    # up: M_U3 = M_Q3 = M: linear C3 = 2 x^2 v'/M ; exact y_t = 2 x^2 v' M/(M^2 + x^2 v'^2); c_Q = M / sqrt(M^2 + x^2 v'^2)
    Hu = Cu @ Cu.conj().T; w, Uu = np.linalg.eigh(Hu); yu = np.sqrt(abs(w)); a = 2 * x3["u"] / yu[2]; yu = yu.copy(); yt = 2 * x3["u"] * a / (1 + a * a); cQ = a / math.sqrt(1 + a * a); yu[2] = yt
    def direct(C, x, K):
        w, V = np.linalg.eigh(C); Y = V @ np.diag(w / np.sqrt(1 + (w / x)**2)) @ V.conj().T; u, s, _ = np.linalg.svd(K @ Y); o = np.argsort(s); return s[o], u[:, o]
    K = np.eye(3, dtype=complex) + (cQ - 1) * np.outer(Uu[:, 2], Uu[:, 2].conj()); yd, Ud = direct(Cd, x3["d"], K); ye, Ue = direct(Ce, x3["e"], K if ct else np.eye(3)); return yu, yd, ye, Uu.conj().T @ Ud
def angles(V):
    a = abs(V); s13 = a[0, 2]; c = math.sqrt(1 - s13**2); s12, s23 = a[0, 1] / c, a[1, 2] / c; J = (V[0, 1] * V[1, 2] * V[0, 2].conj() * V[1, 1].conj()).imag; c12, c23 = math.sqrt(1 - s12**2), math.sqrt(1 - s23**2); sd = J / (s12 * s23 * s13 * c12 * c23 * c * c); cd = (s12**2 * s23**2 + c12**2 * c23**2 * s13**2 - a[2, 0]**2) / (2 * s12 * s23 * c12 * c23 * s13); return math.asin(s12), math.asin(s23), math.asin(s13), math.atan2(sd, cd)
def gamma(V): return math.degrees(np.angle(-V[0, 0] * V[0, 2].conj() / (V[1, 0] * V[1, 2].conj())))
sh = lambda t: t**3
FAST = False   # True: tree level without running, only used to find starting points
def model(p, xu, sp, c=3., s=1.):
    """p: ln M1, ln M2, ln M3, cbrt mu, cbrt a (3), ln r, ln k, ln xd"""
    M = np.exp(p[:3]); S = np.diag(M / M[0]); a = sh(np.array(p[4:7])); MU = S * M[0]; MD = math.exp(p[7]) * M[0] * (S + sh(p[3]) * np.eye(3) + 1j * cross(a)); ME = math.exp(p[7] + p[8]) * M[0] * (c * S + s * circ(a * np.array([sp, 1, 1]))); xd = math.exp(p[9]); C, x3, th = ({f: n * VP * x * x * np.linalg.inv(m_) for f, n, x, m_ in (('u', 2., xu, MU), ('d', 1., xd, MD), ('e', 1., xd, ME))}, dict(u=xu, d=xd, e=xd), {}) if FAST else run(MU, MD, ME, xu, xd); return (*light(C["u"], C["d"], C["e"], x3), th, x3)
def residuals(p, xu, sp, c=3., s=1., te=.01, detail=False):
    yu, yd, ye, V, th, x3 = model(p, xu, sp, c, s); an = angles(V); r = [math.log(yu[i] / INP[k][0]) / (INP[k][1] / INP[k][0]) for i, k in enumerate("uct")] + [math.log(yd[i] / INP[k][0]) / (INP[k][1] / INP[k][0]) for i, k in enumerate("dsb")] + [math.log(ye[i] / INP[k][0]) / te for i, k in enumerate("eml")] + [(an[0] - CKM["t12"][0]) / CKM["t12"][1], (an[1] - CKM["t23"][0]) / CKM["t23"][1], (an[2] - CKM["t13"][0]) / CKM["t13"][1], (an[3] - CKM["d"][0]) / CKM["d"][1]]
    return (np.array(r), V, ye, th, x3) if detail else np.array(r)
def start(rng, xu):
    """random start, only orders of magnitude"""
    return np.array([math.log(2 * xu**2 * VP / INP[k][0]) + rng.normal(0, .3) for k in "uct"] + [np.cbrt(rng.choice([-1, 1]) * 10 ** rng.uniform(-4.5, -1.5))] + list(np.cbrt(rng.choice([-1, 1], 3) * 10 ** rng.uniform([-4, -3, -1.5], [-1.5, -1, 0]))) + [math.log(1e-4) + rng.normal(0, 1.), 0., math.log(.011) + rng.normal(0, .1)])
def fit1(q):
    seed, xu, sp, free = q; rng = np.random.default_rng(seed); p0 = start(rng, xu); ex = {"": [], "c": [3.], "s": [1.]}[free]; f = lambda z: residuals(z[:10], xu, sp, z[10] if free == "c" else 3., z[10] if free == "s" else 1.)
    global FAST
    try:
        FAST = True; pre = []
        for _ in range(12):
            try: q0 = least_squares(lambda z: residuals(z, xu, sp, te=.05), start(rng, xu), x_scale=np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05], max_nfev=200, loss='soft_l1', f_scale=10.); pre.append((q0.cost, q0.x))
            except Exception: pass
        FAST = False; p0 = min(pre, key=lambda z: z[0])[1]
        b = least_squares(f, np.r_[p0, ex], x_scale=np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05, [.1] * len(ex)], diff_step=1e-5, max_nfev=60, loss="soft_l1", f_scale=10.); b = least_squares(f, b.x, x_scale=np.r_[.1, .1, .1, .003, .003, .006, .02, .1, .1, .05, [.1] * len(ex)], diff_step=1e-5, max_nfev=60)
    except Exception as e: return (9e9, repr(e))
    r, V, ye, th, x3 = residuals(b.x[:10], xu, sp, b.x[10] if free == "c" else 3., b.x[10] if free == "s" else 1., detail=True); J = np.linalg.pinv(b.jac.T @ b.jac); return (2 * b.cost, dict(sp=sp, xu=xu, free=free, p=b.x.tolist(), extra=b.x[10:].tolist(), err=np.sqrt(np.diag(J))[10:].tolist(), gamma=gamma(V), V=abs(V).round(5).tolist(), k=math.exp(b.x[8]), xd=math.exp(b.x[9]), mu=sh(b.x[3]), a=sh(b.x[4:7]).tolist(), res=r.round(2).tolist(), th={a: [float(z) for z in t] for a, t in th.items()}, x3=x3))
# ---------- 4. random test: quark core at v', no running ----------
def core(y, sg, T, mr):
    S = np.array([1., sg[0] * mr[0], sg[1] * mr[0] * mr[1]]); M = np.diag(S) + sh(y[0]) * np.eye(3) + 1j * cross(sh(y[1:4])); w, U = np.linalg.eigh(M); o = np.argsort(-abs(w)); w, U = abs(w[o]), U[:, o]; V = U; an = angles(V); dd = (an[3] - T[3] + math.pi) % (2 * math.pi) - math.pi; return np.array([(math.log(w[0] / w[1]) - mr[2]) / .019, (math.log(w[1] / w[2]) - mr[3]) / .016, math.log(an[0] / T[0]) / .0036, math.log(an[1] / T[1]) / .0099, math.log(an[2] / T[2]) / .022, dd / .023])
def rnd(seed):
    rng = np.random.default_rng(abs(seed)); mr = (INP["u"][0] / INP["c"][0], INP["c"][0] / INP["t"][0], math.log(INP["s"][0] / INP["d"][0]), math.log(INP["b"][0] / INP["s"][0]))
    if seed < 0: T = [CKM["t12"][0], CKM["t23"][0], CKM["t13"][0], CKM["d"][0]]; rng = np.random.default_rng(99)
    else: a, b = 10 ** rng.uniform(-1.3, -.3), 10 ** rng.uniform(-2, -1); T = [a, b, a * b * 10 ** rng.uniform(-1, 0), rng.uniform(-math.pi, math.pi)]
    best = 9e9
    for sg in itertools.product((1, -1), (1, -1)):
        for _ in range(15):
            y = np.cbrt(rng.choice([-1, 1], 4) * 10 ** rng.uniform([-5, -4, -3.5, -2], [-1, -.5, 0, .5]))
            try: best = min(best, 2 * least_squares(core, y, args=(sg, T, mr), x_scale="jac", max_nfev=100).cost)
            except Exception: pass
    return seed, best
if __name__ == "__main__":
    m = sys.argv[1]
    if m == "loops": print("Standard Model (known: u: 3/2 u... leg+vertex = +1/2, -3/2):", loops(True)); print("partners:", loops()); json.dump(dict(sm=loops(True), so10=loops()), open("independent_loops.json", "w"), indent=1)
    if m in ("fit", "freed"):
        J = [(s, .55, sp, "") for sp in (1, -1) for s in range(24)] if m == "fit" else [(s, .55, sp, fr) for sp in (1, -1) for fr in ("c", "s") for s in range(12)]
        with Pool(8) as P: R = P.map(fit1, J, chunksize=1)
        R = [r for r in R if isinstance(r[1], dict)]; R.sort(key=lambda r: r[0]); print("starts", len(J), "chi2 of all:", [round(r[0], 1) for r in R][:24])
        for sp in (1, -1):
            for fr in (("",) if m == "fit" else ("c", "s")):
                r = [r for r in R if r[1]["sp"] == sp and r[1]["free"] == fr]
                if r: c, o = r[0]; print(f"sign {sp:+d} {fr or 'fixed'}: chi2 {c:.2f} extra {np.round(o['extra'], 4)} +- {np.round(o['err'], 4)} gamma {o['gamma']:.2f} k {o['k']:.3f} x_d {o['xd']:.4f} mu {o['mu']:.5f} a {np.round(o['a'], 5)} res {o['res']}")
        json.dump([[c, o] for c, o in R[:12]], open(f"independent_{m}.json", "w"), indent=1, default=float)
    if m == "random":
        n = int(sys.argv[2])
        with Pool(8) as P: R = P.map(rnd, range(-1, n), chunksize=2)
        d = R[0][1]; v = np.sort([b for _, b in R[1:]]); print("data", round(d, 2), " random below 5, 10, 20:", [(int((v < c).sum())) for c in (5, 10, 20)], "of", n, "smallest", v[:5].round(1)); json.dump(dict(data=d, random=v.tolist()), open("independent_random.json", "w"))
