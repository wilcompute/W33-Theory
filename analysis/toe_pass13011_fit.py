"""Pass 13011, part 2.  Refit with the relation imposed at L: M_u = S, M_d = r (S + mu_d + i[A]x), M_e = r (c S + mu_e + i[A]x).
 Quarks: 8 numbers (S1, S2, S3, mu_d, A, r) for 10 observables at fixed couplings x_u, x_d at L.  Leptons: + mu_e, coupling ratio x_e/x_d (fixed 1 or free), 3 observables.
 Parts: scan | lepton | predict"""
from toe_pass13011_rge import *
from toe_pass13007_predict import angs
YT = .5108 * Y['t'] / 0.535439 if 'TOE_VP' in os.environ else .5108; YB = .5108 * Y["b"] / Y["t"]    # y_t from the 2026 top mass; m_b/m_t from the tables
P0 = X0; LG = [math.log(Y[k]) for k in "uct"]
def unpack(y): M = np.exp(y[:3]); s = M[0]; return M, sh(y[3]) * s, sh(y[4:7]) * s, math.exp(y[7])
def mats(y, sg): M, mu, A, r = unpack(y); S = M * np.array([1, sg[0], sg[1]]); return S, dict(u=np.diag(S), d=r * herm(S + mu, A))
def obs(R, T=T0):
    C = R.C; INV[:] = [0, 0]; r, V = obsq(C["u"], C["d"], T); c = light(C["u"])[0][2]; xx = R.x3["u"]
    k = 1 / math.sqrt(1 + (c / xx)**2); r = r.copy(); r[1] += math.log(k) / SM[1]; b = light(C["d"])[0][2]; return np.r_[r, math.log(c * k / YT) / .01, math.log(b / YB) / .012], V, k, xx
def quark(xu, xd, L, sg, y0=None, full=False, T=T0):
    x = dict(u=xu, d=xd)
    if y0 is None: y0 = np.r_[[math.log(xu**2 * VP / Y[k]) - .0 for k in "uct"], P0[:4], math.log(xd**2 / xu**2 * Y["u"] / Y["d"] / .42)]
    f = lambda y: obs(Run(x, mats(y, sg)[1], L), T)[0]
    # first scale guess
    y = np.array(y0)
    if full is not None:
        for _ in range(4):
            R = Run(x, mats(y, sg)[1], L); lu = light(R.C["u"])[0]; _, _, k, _ = obs(R); d = np.log(lu * [1, 1, 1]) - [math.log(Y["u"]), math.log(Y["c"]), math.log(YT / min(1, max(k, .2)))]; y[:3] += np.clip(d, -2, 2); y[7] += math.log(light(R.C["d"])[0][2] / YB)
    b = least_squares(f, y, x_scale=np.r_[.05, .05, .05, .002, .002, .004, .01, .05], diff_step=1e-5, max_nfev=40); return 2 * b.cost, b.x, b.fun
def jq(q):
    xu, xd, L = q; B = []
    for sg in SG:
        try: c, y, r = quark(xu, xd, L, sg)
        except Exception as e: print(q, sg, repr(e)); continue
        R = Run(dict(u=xu, d=xd), mats(y, sg)[1], L); r, V, k, xx = obs(R); M, mu, A, rr = unpack(y); B.append(dict(xu=xu, xd=xd, L=L, sg=sg, chi2=c, y=y.tolist(), res=np.round(r, 2).tolist(), Vus=abs(V[0, 1]), abg=angs(V).tolist(), r=rr, xu_v=xx, mu=mu / M[0], A=(A / M[0]).tolist(), th={f: R.th[f] for f in "ud"}))
    return min(B, key=lambda b: b["chi2"]) if B else None
def allr(y, x, sg, L, c, te, tie, LT=(LEPT, BT)):   # y = quark 8, mu_e, (ln x_e/x_d)
    S, M = mats(y, sg); m, mu, A, r = unpack(y); xe = x["d"] * (1. if tie else math.exp(y[9])); M["e"] = r * herm(c * S + sh(y[8]) * m[0], A); R = Run(dict(x, e=xe), M, L); q = obs(R)[0]; e = light(R.C["e"])[0]; b = light(R.C["d"])[0][2]
    return np.r_[q, (np.diff(np.log(e)) - LT[0]) / te, (math.log(e[2] / b) - LT[1]) / math.hypot(te, .012)], R, e
def je(q):
    (xu, xd, L), c, te, tie = q[:4]; LT = q[4] if len(q) > 4 else (LEPT, BT); x = dict(u=xu, d=xd); B = []
    for sg in SG:
        c0, y0, _ = quark(xu, xd, L, sg); pre = []; S, _ = mats(y0, sg); m, mu, A, r = unpack(y0)
        for me in [s * 10**t for s in (1, -1) for t in np.linspace(-4.5, -1.5, 60)]:
            w = np.sort(1 / abs(np.linalg.eigvalsh(herm(c * S + me * m[0], A)))); pre.append((float(np.abs(np.diff(np.log(w)) - LT[0]).sum()), me))
        mins = [pre[i] for i in range(1, len(pre) - 1) if pre[i][0] <= min(pre[i-1][0], pre[i+1][0])]
        for _, me in sorted(mins)[:3]:
            y = np.r_[y0, np.cbrt(me)] if tie else np.r_[y0, np.cbrt(me), 0.]
            try: b = least_squares(lambda z: allr(z, x, sg, L, c, te, tie, LT)[0], y, x_scale=np.r_[.05, .05, .05, .002, .002, .004, .01, .05, .003, [] if tie else .05], diff_step=1e-5, max_nfev=25)
            except Exception: continue
            f, R, e = allr(b.x, x, sg, L, c, te, tie, LT); _, V, _, xx = obs(R); B.append(dict(x=[xu, xd, L], c=c, te=te, tie=tie, sg=sg, chi2=2 * b.cost, y=b.x.tolist(), res=np.round(f, 2).tolist(), xe_xd=1. if tie else math.exp(b.x[9]), abg=angs(V).tolist(), Vus=abs(V[0, 1]), xu_v=xx, th=R.th))
    return q, min(B, key=lambda b: b["chi2"]) if B else None
if __name__ == "__main__":
    np.set_printoptions(precision=5, suppress=True, linewidth=170); p = sys.argv[1]; dst = lambda n: os.path.join(ROOT, "data", f"toe_pass13011_{n}.json")
    if p == "scan":
        J = [(u, d, L) for L in (3e16, 2e17) for u in (.4, .55, .7, .9, 1.1) for d in (.05, .2, .4, .7, 1., 1.3)]
        with Pool(8) as P: O = [o for o in P.imap(jq, J) if o]
        for o in O: print(f"L {o['L']:.0e} xu {o['xu']} xd {o['xd']} xu(v') {o['xu_v']:.2f} chi2 {o['chi2']:.2f} Vus {o['Vus']:.4f} abg {np.round(o['abg'],1)} r {o['r']:.3f} res {o['res']}")
        json.dump(O, open(dst("scan"), "w"), indent=1, default=float)
    if p == "lepton":
        G = [((u, d, 2e17), c, te, tie) for c in (2, 2.5, 3, 3.5, 4) for (u, d) in ((.55, .2), (.8, .4), (.8, .7)) for te in (.01, .03) for tie in (True, False)]
        O = []
        with Pool(8) as P:
            for q, o in P.imap(je, G):
                if o: O.append(o); print(f"c {o['c']} xu,xd {o['x'][:2]} te {o['te']} {'xe=xd' if o['tie'] else 'xe free'} chi2 {o['chi2']:.1f} xe/xd {o['xe_xd']:.3f} gamma {o['abg'][2]:.1f} res {o['res']}", flush=True)
        json.dump(O, open(dst("lepton"), "w"), indent=1, default=float)
