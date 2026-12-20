"""Pass 13013, part 3.  Minimal SO(10)-compatible lepton sector: one 10 per family, x_e = x_d, M_e = r(cS + mu_e + t v v^T) real.
 c free (profile over L, x_u, x_d); relations mu_e = k mu_d with c, t free (2 numbers for 3 ratios); control with random lepton masses for the best relation."""
from toe_pass13013_fit import *
def jm(q):
    RG.LEG.clear(); RG.LEG.update(FULL); xu, xd, L, te, k = q[:5]; LT = q[5] if len(q) > 5 else (LEPT, BT); B = []; rng = np.random.default_rng(2); sg = (1, 1)
    _, y0, _ = quark(xu, xd, L, sg); S, _ = mats(y0, sg); m, mu, A, r = unpack(y0); md = np.sort(1 / abs(np.linalg.eigvalsh(herm(S + mu, A))))[2]; v = A / np.linalg.norm(A); st = []
    def full(p): return (p[0], np.cbrt(k) * y0[3], p[1]) if k is not None else p     # c, mu_e^(1/3), t^(1/3)
    def w(p): p = full(p); return np.sort(1 / abs(np.linalg.eigvalsh(np.diag(p[0] * S + sh(p[1]) * m[0]) + sh(p[2]) * m[0] * np.outer(v, v)))) / md
    g = lambda p: np.r_[np.diff(np.log(w(p))) - LT[0], math.log(w(p)[2]) - LT[1]]
    for _ in range(150):
        p = [rng.uniform(1, 4), *np.cbrt(rng.choice([-1, 1], 2) * 10 ** rng.uniform([-5, -4], [-1.5, .5]))]; p = p if k is None else [p[0], p[2]]
        try: b = least_squares(g, p, x_scale="jac", max_nfev=150)
        except Exception: continue
        if not any(np.allclose(b.x, z[1], rtol=1e-2) for z in st): st.append((b.cost, b.x))
    for _, p in sorted(st, key=lambda z: z[0])[:4]:
        def F(z):
            c, me, t = full(z[8:]) if k is None else (z[8], np.cbrt(k) * z[3], z[9]); S2, M = mats(z, sg); m_, mu_, A_, r_ = unpack(z); M["e"] = lepton(S2, np.r_[z[:8], me, t], A_, r_, m_[0], c, "real"); R = Run(dict(u=xu, d=xd, e=xd), M, L); q_ = obs(R)[0]; e = light(R.C["e"])[0]; d = light(R.C["d"])[0][2]; return np.r_[q_, (np.diff(np.log(e)) - LT[0]) / te, (math.log(e[2] / d) - LT[1]) / math.hypot(te, .012)], R
        try: b = least_squares(lambda z: F(z)[0], np.r_[y0, p], x_scale=np.r_[.05, .05, .05, .002, .002, .004, .01, .05, .1, *([.003] if k is None else []), .01], diff_step=1e-5, max_nfev=40)
        except Exception: continue
        f, R = F(b.x); _, V, kk, xx = obs(R); J = b.jac; B.append(dict(xu=xu, xd=xd, L=L, te=te, k=k, chi2=2 * b.cost, quark=float((f[:10]**2).sum()), c=float(b.x[8]), dc=float(np.sqrt(np.linalg.pinv(J.T @ J)[8, 8])), mu=sh(b.x[3]), mu_e=sh(b.x[9]) if k is None else k * sh(b.x[3]), t=sh(b.x[-1]), A=sh(b.x[4:7]).tolist(), r=math.exp(b.x[7]), gamma=float(angs(V)[2]), Vus=abs(V[0, 1]), res=np.round(f, 2).tolist()))
    B.sort(key=lambda o: o["chi2"]); return q[:5], B[:3]
if __name__ == "__main__":
    n = sys.argv[1]; LT = (LEPT, BT)
    if n == "free": J = [(xu, xd, L, .01, None) for L in (3e16, 2e17) for xu in (.55, .8) for xd in (.3, .7, 1.)]
    if n == "relations": J = [(.55, .4, 3e16, .01, k) for k in (0, 1, -1, 1.5, -1.5, 2, -2, 2/3, -2/3, 3, -3, .5, -.5, 4, -4, 6, 7, 10)]
    with Pool(8) as P: O = P.map(jm, J, chunksize=1)
    for q, B in O:
        for o in B[:2 if n == "free" else 1]: print(f"{n} xu {o['xu']} xd {o['xd']} L {o['L']:.0e} k {o['k']}: chi2 {o['chi2']:.1f} (quarks {o['quark']:.1f}) c {o['c']:.3f}+-{o['dc']:.3f} mu_e/mu_d {o['mu_e'] / o['mu']:.2f} t/|A| {o['t'] / np.linalg.norm(o['A']):.4f} gamma {o['gamma']:.1f} Vus {o['Vus']:.4f}")
    json.dump(O, open(os.path.join(ROOT, "data", f"toe_pass13013_min_{n}.json"), "w"), indent=1, default=float)
