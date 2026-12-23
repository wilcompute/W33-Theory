"""Pass 13107: separate code for the version with both up-type partners, U = (3,1,1)_{2/3} and Q = (3,2,2)_{1/3}, plus the leptonic members S0, T_L, T_R of the 45.  Shares no code with independent.py.
U and Q run separately (independent.py uses one averaged coupling and mass).  Loop coefficients by counting components (complex doublet, leg = 1/2 per component pair):
 leg q : U 1/2, Q 1, D 1/2 | leg l : S0 3/8, T 3/4, Delta 1 | leg U^c, D^c, Delta : 1 | leg Q : 1/2 | leg S0 : 3/2, T : 1/2
 vertex: x_U from D -2, x_D from U -2, x_Delta from S0 and T -3/2 in total, others 0 | Higgs trace: 3 U + 6 Q + 3/4 S0 + 3/2 T + 3 D + 2 Delta
Two-loop gauge running and QCD mass terms with partner thresholds optional.  Fit of 13 observables with S = M(1, eps, eps^2)."""
import json, math, os, sys, time
import numpy as np
from multiprocessing import Pool
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
HERE = os.path.dirname(os.path.abspath(__file__)); V, TOP = 1e12, 3e16; P = 16 * math.pi**2; T0, T1 = math.log(V), math.log(TOP); G0 = np.array([.6052**2, .55157**2, .55157**2, 0]); G0[3] = 1 / (1 / (.534498**2 * .6) - 1 / G0[1])
OBS = [3.37e-6, 1.71e-3, .5138, .75e-5, 1.50e-4, .719e-2, 2.7978e-6, 5.8939e-4, 1.0012e-2, .22707, .04650, .00411, 1.139]; ERR = [.08/3.37, .03/1.71, .0048/.5138, .01/.75, .02/1.5, .006/.719, .01, .01, .01, .00082, .00046, .00009, .023]
CAS = dict(U=(4/3, 0, 2/3), Q=(4/3, 3/2, 1/3), D=(4/3, 0, 1/3), E=(0, 3/2, 0), N=(0, 1.6, 0)); LIGHT = dict(U=(4/3, 1/6), Q=(4/3, 1/6), D=(4/3, 1/6), E=(0, 1/2), N=(0, 1/2)); LEG = dict(U=1., Q=.5, D=1., E=1., N=.7)
def f_rep(m, c, s): return np.array(c, float), m * np.array(s, float)
FER = [f_rep(3, [4/3, .75, 0, 1/36], [1, 1.5, 0, 1/6]), f_rep(3, [4/3, 0, .75, 1/36], [1, 0, 1.5, 1/6]), f_rep(3, [0, .75, 0, .25], [0, .5, 0, .5]), f_rep(3, [0, 0, .75, .25], [0, 0, .5, .5])]; SCA = [f_rep(1, [0, .75, 0, .25], [0, .5, 0, .5]), f_rep(1, [0, 0, .75, .25], [0, 0, .5, .5])]
PART = dict(U=[f_rep(2, [4/3, 0, 0, 4/9], [.5, 0, 0, 4/3])], Q=[f_rep(2, [4/3, .75, .75, 1/9], [2, 3, 3, 4/3])], N=[f_rep(1, [0, 2, 0, 0], [0, 2, 0, 0]), f_rep(1, [0, 0, 2, 0], [0, 0, 2, 0])], D=[f_rep(2, [4/3, 0, 0, 1/9], [.5, 0, 0, 1/3])], E=[f_rep(1, [0, .75, .75, 0], [0, 1, 1, 0])])
FLAV = dict(U=1, Q=4, D=1, E=0, N=0)
def gauge_table(th, loops):
    """th: list of (ln mass, kind); piecewise integration of d g^2/dt"""
    C2 = np.array([3, 2, 2, 0.]); y, t, F = G0.copy(), T0, list(FER); ts, ys = [t], [y]
    for a, kind in sorted((min(max(x, T0), T1), k) for x, k in th) + [(T1, None)]:
        if a > t + 1e-9:
            b = -11/3 * C2 + sum(2/3 * s for c, s in F) + sum(1/3 * s for c, s in SCA); B = -np.diag(34/3 * C2**2) + sum(2 * np.outer(s, c) + np.diag(10/3 * C2 * s) for c, s in F) + sum(4 * np.outer(s, c) + np.diag(2/3 * C2 * s) for c, s in SCA); s = solve_ivp(lambda t, g: 2 * g * g / P * (b + loops * (B @ g) / P), (t, a), y, t_eval=np.linspace(t, a, 8), rtol=1e-9); assert s.success; ts += list(s.t[1:]); ys += list(s.y.T[1:]); y, t = s.y[:, -1], a
        if kind: F += PART[kind]
    ts, ys = np.array(ts), np.array(ys); return lambda t: [np.interp(t, ts, ys[:, i]) for i in (0, 1, 3)]
def simple(t): s = (t - T0) / (8 * math.pi**2); return 1 / (1 / G0[0] + 7 * s), 1 / (1 / G0[1] + 19/6 * s), 1 / (1 / G0[3] - 3 * s)
def rates(st, t, g, two, nf, avg):
    a3, a2, ax = g(t); K = {f: st[f][0] @ st[f][0].conj().T for f in st}; tr = lambda f: np.trace(K[f]).real; T = 3 * tr("U") + 6 * tr("Q") + 2.25 * tr("N") + 3 * tr("D") + 2 * tr("E"); out = {}; q = .5 * K["U"] + K["Q"] + .5 * K["D"]; l = 1.125 * K["N"] + K["E"]
    A = dict(U=q - 2 * K["D"], Q=q, D=q - 2 * K["U"], E=l - 1.5 * K["N"], N=l - 1.5 * K["E"]); n2 = two * 2 * (202/3 - 20/9 * nf(t)) * a3**2 / P
    for f, (X, M, C) in st.items():
        c, w, x = CAS[f]; cl, xl = LIGHT[f]; qq = LEG[f] * X.conj().T @ X; e = n2 * (cl > 0); gx = e + 3 * ((c + cl) * a3 + (w + .75) * a2 + (x * x + xl * xl) * ax); gm = e + 6 * (c * a3 + w * a2 + x * x * ax); gc = e + 6 * (cl * a3 + (xl * xl + .25) * ax) + 4.5 * a2; Ac = q if f in "UQD" and False else A[f]
        out[f] = [(Ac @ X + X @ qq + (T - gx) * X) / P, (qq @ M + M @ qq - gm * M) / P, (Ac @ C + C @ Ac + (2 * T - gc) * C) / P]
    return out
def run(MU, MD, ME, xu, xd, two=0, thr=False, n=60):
    mats = dict(U=(xu, MU), Q=(xu, MU), N=(xu, MU), D=(xd, MD), E=(xd, ME)); st = {f: [x * np.eye(3, dtype=complex), M.astype(complex), np.zeros((3, 3), complex)] for f, (x, M) in mats.items()}; g, nf = simple, (lambda t: 6)
    if thr:
        th = [(math.log(m * (.6 if f in "DU" else 1.)), f) for f, (x, M) in mats.items() for m in abs(np.linalg.eigvalsh(M))]; g = gauge_table(th, two); nf = lambda t: 6 + sum(FLAV[k] for m, k in th if m < t)
    x3, m3 = {}, {}; t = T1
    def split(t):
        for f in st:
            while len(st[f][1]):
                X, M, C = st[f]; w, U = np.linalg.eigh(M); j = int(np.argmax(abs(w)))
                if math.log(abs(w[j])) < t: break
                v = X @ U[:, j]; keep = [i for i in range(len(w)) if i != j]; x3[f], m3[f] = float(np.linalg.norm(v)), abs(w[j]); st[f] = [X @ U[:, keep], np.diag(w[keep]).astype(complex), C + np.outer(v, v.conj()) / w[j]]
    split(t)
    while t > T0 + 1e-12:
        h = -min((T1 - T0) / n, t - T0); y0, k = st, []
        for a, prev in ((0, None), (.5, 0), (.5, 1), (1, 2)): k.append(rates(y0 if prev is None else {f: [u + a * h * r for u, r in zip(y0[f], k[prev][f])] for f in y0}, t + a * h, g, two, nf, False))
        st = {f: [u + h / 6 * (p + 2 * q + 2 * r + s) for u, p, q, r, s in zip(y0[f], *(z[f] for z in k))] for f in y0}; t += h; split(t)
    out = {}
    for f, (X, M, C) in st.items():
        if len(M): w, U = np.linalg.eigh(M); j = int(np.argmin(abs(w))); x3[f], m3[f] = float(np.linalg.norm(X @ U[:, j])), abs(w[j]); C = C + X @ np.linalg.inv(M) @ X.conj().T
        out[f] = C * V
    return out, x3, m3
def observables(p, two=0, thr=False, n=60, sp=1):
    p = np.asarray(p); fac = p[11] if len(p) > 11 else 3.
    """p: ln M, step1, step2, cbrt mu, cbrt a (3), ln r, ln k, ln xd, xu"""
    S = np.diag([1, math.exp(-p[1]), math.exp(-p[1] - p[2])]); a = np.array(p[4:7])**3; b = a * [sp, 1, 1]; M = math.exp(p[0]); r = math.exp(p[7]); cr = np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0]]); ci = np.array([[0, b[2], b[1]], [b[2], 0, b[0]], [b[1], b[0], 0]])
    C, x3, m3 = run(S * M, r * M * (S + p[3]**3 * np.eye(3) + 1j * cr), r * math.exp(p[8]) * M * (fac * S + ci), p[10], math.exp(p[9]), two, thr, n); Cu = C["U"] + C["Q"]; w, Uu = np.linalg.eigh(Cu @ Cu.conj().T); yu = np.sqrt(abs(w)); tR, tL = x3["U"] * V / m3["U"], x3["Q"] * V / m3["Q"]; cR, cL = 1 / math.hypot(1, tR), 1 / math.hypot(1, tL); yu[2] = x3["U"] * cL * tR * cR + x3["Q"] * tL * cL * cR
    K = np.eye(3) + (cL - 1) * np.outer(Uu[:, 2], Uu[:, 2].conj())
    tT = p[10] * V / m3["N"]
    def down(C, x, K): w, U = np.linalg.eigh(C); Y = K @ U @ np.diag(w / np.sqrt(1 + (w / x)**2)) @ U.conj().T; u, s, _ = np.linalg.svd(Y); o = np.argsort(s); return s[o], u[:, o]
    yd, Ud = down(C["D"], x3["D"], K); ye, _ = down(C["E"], x3["E"], K); W = Uu.conj().T @ Ud; A = abs(W); s13 = A[0, 2]; c13 = math.sqrt(1 - s13**2); s12, s23 = A[0, 1] / c13, A[1, 2] / c13; c12, c23 = math.sqrt(1 - s12**2), math.sqrt(1 - s23**2); J = (W[0, 1] * W[1, 2] * W[0, 2].conj() * W[1, 1].conj()).imag; sd = J / (s12 * s23 * s13 * c12 * c23 * c13**2); cd = (s12**2 * s23**2 + c12**2 * c23**2 * s13**2 - A[2, 0]**2) / (2 * s12 * s23 * c12 * c23 * s13)
    return np.r_[yu, yd, ye, math.asin(s12), math.asin(s23), math.asin(s13), math.atan2(sd, cd)], math.degrees(np.angle(-W[0, 0] * W[0, 2].conj() / (W[1, 0] * W[1, 2].conj())))
def pulls(o, obs=OBS, err=ERR): return np.r_[np.log(o[:9] / obs[:9]) / err[:9], (o[9:] - obs[9:]) / err[9:]]
XS = np.array([.1, .1, .1, .003, .003, .006, .02, .1, .1, .05, .02, .05])
def fit(q):
    name, o = q; two, thr, mode, drop, t12, xu = o.get("two", 0), o.get("thr", False), o.get("mode", "equal"), o.get("drop", []), o.get("t12", (OBS[9], ERR[9])), o.get("xu"); z = next(o for o in json.load(open(os.path.join(HERE, "nome_test.json"))) if o["L"] == 3e16 and not o["fixed"])["z"]; p = np.r_[z[0], z[1], z[1], z[2:9], z[9], 3.]; obs, err = np.array(OBS), np.array(ERR); obs[9], err[9] = t12; p[10] = xu or p[10]; free = [0, 1, 3, 4, 5, 6, 7, 8, 9] + ([] if xu else [10]) + ([2] if mode == "free" else []) + ([11] if "fac" in o else [])
    if mode == "2pi": free.remove(1); p[1] = p[2] = 2 * math.pi
    def full(y):
        a = p.copy(); a[free] = y
        if mode == "equal": a[2] = a[1]
        return a
    def raw(y): return pulls(observables(full(y), two, thr)[0], obs, err)
    def f(y): v = raw(y); v[drop] = 0; return v
    b = least_squares(f, p[free], x_scale=XS[free], diff_step=1e-5, max_nfev=25); a = full(b.x); C = np.linalg.pinv(b.jac.T @ b.jac, rcond=1e-12); r = dict(name=name, fac=[a[11], math.sqrt(C[-1, -1])] if 11 in free else 3, chi2=2 * b.cost, npar=len(free), step=a[1], step2=a[2], step_err=math.sqrt(C[free.index(1), free.index(1)]) if 1 in free else 0, step2_err=math.sqrt(C[free.index(2), free.index(2)]) if 2 in free else None, xu=a[10], xu_err=math.sqrt(C[free.index(10), free.index(10)]) if 10 in free else 0, k=math.exp(a[8]), xd=math.exp(a[9]), M=math.exp(a[0]), r=math.exp(a[7]), mu=a[3]**3, a=(a[4:7]**3).tolist(), gamma=observables(a, two, thr)[1], p=a.tolist(), res=raw(b.x).round(2).tolist())
    for d in drop:
        J = np.array([(raw(b.x + np.eye(len(free))[i] * 1e-2 * XS[free[i]])[d] - raw(b.x)[d]) / (1e-2 * XS[free[i]]) for i in range(len(free))]); r["pred"] = [obs[d] + raw(b.x)[d] * err[d], math.sqrt(J @ C @ J) * err[d]]; r["sensitivity"] = (-(C @ b.jac.T).T @ J * err[d]).tolist()
    return r
if __name__ == "__main__":
    S = lambda v: math.asin(v); full = dict(two=1, thr=True); Q = [("one loop", {}), ("one loop 2pi", dict(mode="2pi")), ("thresholds", dict(thr=True)), ("two loops", full), ("two loops 2pi", dict(full, mode="2pi")), ("two loops free", dict(full, mode="free", xu=.585)), ("no theta12", dict(full, drop=[9])), ("no gamma", dict(full, drop=[12])), ("K_l3", dict(full, t12=(S(.22308), .00055))), ("K_mu2", dict(full, t12=(S(.23131 * .9737), .0005))), ("draft x=.55 free", dict(mode="free", xu=.55)), ("factor", dict(mode="free", xu=.55, fac=1)), ("no theta12 2pi", dict(full, drop=[9], mode="2pi"))]
    t = time.time()
    with Pool(8) as P_: O = P_.map(fit, Q, chunksize=1)
    print("seconds", round(time.time() - t))
    for o in O: print(o["name"], "chi2 %.2f step %.4f+-%.4f %.4f xu %.4f+-%.4f k %.4f xd %.5f M %.2e r %.2e gamma %.2f" % (o["chi2"], o["step"], o["step_err"], o["step2"], o["xu"], o["xu_err"], o["k"], o["xd"], o["M"], o["r"], o["gamma"]), o["fac"], o.get("pred", ""), o["res"])
    json.dump(O, open(os.path.join(HERE, "rebuild_two.json"), "w"), indent=1, default=float)
