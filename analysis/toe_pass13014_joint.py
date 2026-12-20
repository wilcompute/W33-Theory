"""Pass 13014, part 5.  Joint fit with a direct third family:  y = C / sqrt(1 + (C/x)^2) for b and tau (x_D, x_Delta at v' from one x_d at L).
   M_u = S + i r_u A (same absolute B-L arrow as in the down sector if uni = 1),  M_D = r (S + mu_d + i[A]x),  M_Delta = r k (c S + s |eps|A + mu_e)
 Parts: fit (c = 3, s = 1, mu_e = 0: free S1-3, mu_d, A1-3, r, k, x_d = 10 numbers for 13) | free (c, s or mu_e free) | leave (predict |V_us|, |V_cb|, |V_ub|, gamma each from the rest) | control n"""
import toe_pass13011_rge as RG
from toe_pass13013_fit import *
from toe_pass13014_s4 import dt
def direct(C, x): return C / np.sqrt(1 + (C / x)**2)
def F(y, L, xu, sg, sp, c, s, me, uni, te=.01, w=None, T=T0, LT=LEPT, full=False):
    """y: S 3, mu_d, A 3, r, ln k, ln x_d"""
    S, M = mats(y[:8], sg); m, mu, A, r = unpack(y[:8]); xd = math.exp(y[9]); M["u"] = (np.diag(S) + uni * r * 1j * np.einsum("i,ijk->jk", A, __import__("toe_pass13006_shared").AX)).astype(complex); M["e"] = (r * math.exp(y[8]) * (np.diag(c * S + me * m[0]) + s * dt(A * np.array([sp, 1, 1])))).astype(complex)
    R = Run(dict(u=xu, d=xd, e=xd), M, L); INV[:] = [0, 0]; q, V = obsq(R.C["u"], R.C["d"], T); q = q.copy(); cu, cd, ce = (light(R.C[f])[0] for f in "ude"); yu, yd, yl = direct(cu[2], R.x3["u"]), direct(cd, R.x3["d"]), direct(ce, R.x3["e"])
    q[1] += math.log(yu / cu[2]) / SM[1]; q[2] += math.log(yd[1] / cd[1]) / SM[2]; q[3] += (math.log(yd[2] / cd[2]) - math.log(yd[1] / cd[1])) / SM[3]
    if w is not None: q = q * w
    f = np.r_[q, math.log(yu / YT) / .01, math.log(yd[2] / YB) / .012, (np.diff(np.log(yl)) - LT) / te, (math.log(yl[2] / yd[2]) - BT) / math.hypot(te, .012)]; return (f, V, R, yl) if full else f
def start(L, xu, xd, sg): _, y0, _ = quark(xu, xd, L, sg); return np.r_[y0, math.log(.8), math.log(xd)]
XS = np.r_[.05, .05, .05, .002, .002, .004, .01, .05, .03, .03]
def jf(q):
    RG.LEG.clear(); RG.LEG.update(FULL); L, xu, sg, sp, c, s, me, uni, te, free = q; y0 = start(L, xu, .0105, sg); ex = {"": [], "c": [c], "s": [s], "cs": [c, s], "m": [me]}[free]
    def g(z, full=False): e = list(z[10:]); cc, ss, mm = (e[0] if "c" in free else c), (e[-1] if "s" in free else s), (e[0] if "m" in free else me); return F(z[:10], L, xu, sg, sp, cc, ss, mm, uni, te, full=full)
    try: b = least_squares(g, np.r_[y0, ex], x_scale=np.r_[XS, [.1] * len(ex) if free != "m" else [.001]], diff_step=1e-5, max_nfev=60)
    except Exception as e: return dict(q=list(q), err=repr(e))
    f, V, R, yl = g(b.x, True); J = np.linalg.pinv(b.jac.T @ b.jac); return dict(q=list(q), chi2=2 * b.cost, res=np.round(f, 2).tolist(), extra=b.x[10:].tolist(), extra_err=np.sqrt(np.diag(J))[10:].tolist(), k=math.exp(b.x[8]), xd=math.exp(b.x[9]), r=math.exp(b.x[7]), abg=angs(V).tolist(), V=abs(V).tolist(), x3={a: R.x3[a] for a in "ude"}, eps=float(yl[2] / light(R.C["e"])[0][2]), y=b.x.tolist(), M={a: R.th[a] for a in "ude"})
def jl_(q):
    RG.LEG.clear(); RG.LEG.update(FULL); nm, i, sg, sp = q; v, W = T0; C = np.linalg.inv(W.T @ W); C = C.copy(); C[i, :] = 0; C[:, i] = 0; C[i, i] = 1e4; T = (v, np.linalg.inv(np.linalg.cholesky(C))); y0 = start(3e16, .55, .0105, sg); g = lambda z, full=False: F(z, 3e16, .55, sg, sp, 3., 1., 0., 1., T=T, full=full); b = least_squares(g, y0, x_scale=XS, diff_step=1e-5, max_nfev=60); J = np.linalg.pinv(b.jac.T @ b.jac)
    def val(z): V = g(z, True)[1]; a = abs(V); cc = math.sqrt(1 - a[0, 2]**2); return [a[0, 1] / cc, a[1, 2] / cc, a[0, 2], math.radians(angs(V)[2])][i]
    h = 1e-4 * XS * 10; D = np.array([(val(b.x + h * e) - val(b.x - h * e)) / (2 * h[k]) for k, e in enumerate(np.eye(10))]); return nm, 2 * b.cost, val(b.x), float(math.sqrt(D @ J @ D)), (math.exp(v[i]) if i < 3 else v[3]), float(math.sqrt(np.linalg.inv(W.T @ W)[i, i]) * (math.exp(v[i]) if i < 3 else 1))
if __name__ == "__main__":
    p = sys.argv[1]; dst = os.path.join(ROOT, "data", f"toe_pass13014_joint_{p}.json"); np.set_printoptions(precision=4, suppress=True)
    if p in ("fit", "free"):
        if p == "fit": J = [(L, xu, sg, sp, 3., 1., 0., uni, te, "") for L in (3e16, 2e17) for xu in (.55,) for sg in SG for sp in (1, -1) for uni in (0., 1.) for te in (.01,)] + [(3e16, .8, sg, sp, 3., 1., 0., 1., .01, "") for sg in SG for sp in (1, -1)]
        else: J = [(3e16, .55, sg, sp, 3., 1., 0., 1., .01, fr_) for sg in SG for sp in (1, -1) for fr_ in ("c", "s", "m")] + [(3e16, .55, (1, 1), sp, c, 1., 0., 1., .01, "") for sp in (1, -1) for c in (1., 1.5, 2., 2.5, 3.5, 4.)]
        with Pool(8) as P: O = P.map(jf, J, chunksize=1)
        for o in O: print(o["q"], o.get("err") or f"chi2 {o['chi2']:.1f} extra {np.round(o['extra'], 4)}+-{np.round(o['extra_err'], 4)} k {o['k']:.3f} x_d {o['xd']:.4f} r {o['r']:.1e} eps {o['eps']:.3f} gamma {o['abg'][2]:.1f} Vus {o['V'][0][1]:.4f} res {o['res']}")
    if p == "leave":
        with Pool(8) as P: O = P.map(jl_, [(n, i, sg, sp) for i, n in enumerate(("Vus", "Vcb", "Vub", "gamma")) for sg in SG for sp in (1, -1)], chunksize=1)
        for o in O: print(o[0], f"chi2 {o[1]:.1f} predicted {o[2]:.5f} +- {o[3]:.5f}, measured {o[4]:.5f} +- {o[5]:.5f}")
    json.dump(O, open(dst, "w"), indent=1, default=float)
