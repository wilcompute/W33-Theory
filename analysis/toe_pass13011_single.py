"""Pass 13011, part 3.  One coupling x for all partners at L: x_u = x_d = x_e = x_n = x.  Neutrino partners included (masses x^2 v^2/m_nu, real family directions from the PMNS fit).
 M_u = S, M_d = r(S + mu_d + iA), M_e = r(cS + mu_e + iA).  10 numbers (S1-3, mu_d, A1-3, r, mu_e, x) for 13.  Parts: grid | factor | neff"""
from toe_pass13011_fit import *
from toe_pass13006_lepton import ang, dl, rot
MNU = np.sqrt(.0061**2 + np.array([0, 7.49e-5, 2.513e-3]))
def nudir(y, sg, c, seed=0):   # real neutrino basis with the observed angles, delta nearest 195
    S, M = mats(y, sg); m, mu, A, r = unpack(y); w, U = np.linalg.eigh(herm(c * S + sh(y[8]) * m[0], A)); U = U[:, np.argsort(1 / abs(w))]; rng = np.random.default_rng(seed); t = np.array([.3039, .0224, .48]); best = None
    for _ in range(40):
        b = least_squares(lambda a: (ang(U.conj().T @ rot(a)) - t) / [.0055, .00055, .015], rng.uniform(-math.pi, math.pi, 3), method="lm")
        if b.cost < 1e-8:
            O = rot(b.x); d = dl(U.conj().T @ O) % 360
            if best is None or abs(d - 195) < abs(best[0] - 195): best = (d, O)
    return best
def fr(y, x, xn, sg, L, c, te, O, LT, rat=(1, 1, 1)):
    S, M = mats(y, sg); m, mu, A, r = unpack(y); M["e"] = r * herm(c * S + sh(y[8]) * m[0], A); R = Run(dict(u=x * rat[0], d=x, e=x * rat[1]), M, L, nu=(xn, xn**2 * 3.03e13 / MNU, O) if xn else None); q = obs(R)[0]; e = light(R.C["e"])[0]; b = light(R.C["d"])[0][2]
    return np.r_[q, (np.diff(np.log(e)) - LT[0]) / te, (math.log(e[2] / b) - LT[1]) / math.hypot(te, .012)], R
def job(q):
    """fixed x, x_n, L, c"""
    x, xn, L, c, te, xu = q[:6]; LT = q[6] if len(q) > 6 else (LEPT, BT); xu = xu or x; B = []
    for sg in SG:
        c0, y0, _ = quark(xu, x, L, sg); S, _ = mats(y0, sg); m, mu, A, r = unpack(y0); pre = []
        for me in [s * 10**t for s in (1, -1) for t in np.linspace(-4.5, -1.5, 60)]: w = np.sort(1 / abs(np.linalg.eigvalsh(herm(c * S + me * m[0], A)))); pre.append((float(np.abs(np.diff(np.log(w)) - LT[0]).sum()), me))
        mins = [pre[i] for i in range(1, len(pre) - 1) if pre[i][0] <= min(pre[i-1][0], pre[i+1][0])]
        for _, me in sorted(mins)[:3]:
            y = np.r_[y0, np.cbrt(me)]; O = nudir(y, sg, c)
            if O is None: continue
            d, O = O; g = lambda z: fr(z, x, xn, sg, L, c, te, O, LT, (xu / x, 1, 1))
            try: b = least_squares(lambda z: g(z)[0], y, x_scale=np.r_[.05, .05, .05, .002, .002, .004, .01, .05, .003], diff_step=1e-5, max_nfev=25)
            except Exception: continue
            f, R = g(b.x); _, V, k, xx = obs(R); B.append(dict(x=x, xn=xn, xu=xu, L=L, c=c, te=te, sg=sg, chi2=2 * b.cost, y=b.x.tolist(), res=np.round(f, 2).tolist(), delta=d, abg=angs(V).tolist(), Vus=abs(V[0, 1]), xu_v=xx, r=math.exp(b.x[7]), mus=[sh(b.x[3]), sh(b.x[8])], A=sh(b.x[4:7]).tolist(), th=R.th))
    return q, min(B, key=lambda b: b["chi2"]) if B else None
def show(o): return f"L {o['L']:.0e} c {o['c']} x {o['x']} xu {o['xu']} xn {o['xn']} te {o['te']} chi2 {o['chi2']:.2f} xu(v') {o['xu_v']:.2f} r {o['r']:.3f} gamma {o['abg'][2]:.1f} Vus {o['Vus']:.4f} res {o['res']}"
def run(J, n):
    O = []
    with Pool(8) as P:
        for q, o in P.imap(job, J):
            if o: O.append(o); print(show(o), flush=True)
    json.dump(O, open(os.path.join(ROOT, "data", f"toe_pass13011_{n}.json"), "w"), indent=1, default=float)
if __name__ == "__main__":
    p = sys.argv[1]
    if p == "grid": run([(x, x, L, 3, te, 0) for L in (3e16, 2e17) for te in (.01, .03) for x in (.6, .8, 1., 1.2, 1.4, 1.6)], "single")
    if p == "factor": run([(x, x, 2e17, c, .03, 0) for c in (1, 1.5, 2, 2.5, 2.8, 3, 3.2, 3.5, 4) for x in (.8, 1.2)], "factor")
