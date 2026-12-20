"""Pass 13011, part 4.  S along a U(1) direction of SO(10) with the partners in 16: couplings to S in the ratio u : d : e = 1 : r : 3r with r = 1/2 for hypercharge (4/3 : 2/3 : 2).  r = 1 for B-L.
 How unequal must the couplings x be at L?  Free: S1-3, mu_d, A, mu_e, x_d/x_u, x_e/x_d.  x_n = x_e.  A prior p on both logarithms measures the cost of near-equality."""
from toe_pass13011_single import *
def job2(q):
    xu, L, r0, te, pr = q; B = []; LT = (LEPT, BT); c = 3
    for sg in SG:
        rd = {.5: 1.08, 1.: 1.5}[r0]; c0, y0, _ = quark(xu, xu * rd, L, sg); S, _ = mats(y0, sg); m, mu, A, r = unpack(y0); pre = []
        for me in [s * 10**t for s in (1, -1) for t in np.linspace(-4.5, -1.5, 60)]: w = np.sort(1 / abs(np.linalg.eigvalsh(herm(c * S + me * m[0], A)))); pre.append((float(np.abs(np.diff(np.log(w)) - LT[0]).sum()), me))
        mins = [pre[i] for i in range(1, len(pre) - 1) if pre[i][0] <= min(pre[i-1][0], pre[i+1][0])]
        for _, me in sorted(mins)[:2]:
            y = np.r_[y0, np.cbrt(me)]; y[7] = math.log(rd); z0 = np.r_[y, math.log(1.1)]; O = nudir(np.r_[y0, np.cbrt(me)], sg, c)
            if O is None: continue
            def g(z):
                yy = z[:9].copy(); yy[7] = math.log(r0); xd = xu * math.exp(z[7]); xe = xd * math.exp(z[9]); f, R = fr(yy, xd, xe, sg, L, c, te, O[1], LT, (xu / xd, xe / xd)); return np.r_[f, z[7] / pr, z[9] / pr], R
            try: b = least_squares(lambda z: g(z)[0], z0, x_scale=np.r_[.05, .05, .05, .002, .002, .004, .01, .02, .003, .02], diff_step=1e-5, max_nfev=30)
            except Exception as e: continue
            f, R = g(b.x); _, V, k, xx = obs(R); B.append(dict(xu=xu, L=L, r0=r0, te=te, prior=pr, chi2=2 * b.cost, chi2_data=float((f[:13]**2).sum()), xd_xu=math.exp(b.x[7]), xe_xd=math.exp(b.x[9]), abg=angs(V).tolist(), Vus=abs(V[0, 1]), xu_v=xx, mus=[sh(b.x[3]), sh(b.x[8])], A=sh(b.x[4:7]).tolist(), S=np.exp(b.x[:3]).tolist(), sg=sg, y=b.x.tolist(), res=np.round(f, 2).tolist(), th=R.th, delta=O[0]))
    return min(B, key=lambda b: b["chi2"]) if B else None
if __name__ == "__main__":
    J = [(x, L, r, te, pr) for r in (.5, 1.) for L in (3e16, 2e17) for x in (.55, .7, .9, 1.2) for te, pr in ((.01, 10.), (.03, .1), (.03, .05))]
    with Pool(8) as P: O = [o for o in P.imap(job2, J) if o]
    for o in O: print(f"r {o['r0']} L {o['L']:.0e} xu {o['xu']} te {o['te']} prior {o['prior']} chi2 {o['chi2']:.1f} data {o['chi2_data']:.1f} xd/xu {o['xd_xu']:.3f} xe/xd {o['xe_xd']:.3f} xu(v') {o['xu_v']:.2f} gamma {o['abg'][2]:.1f} mu_e/mu_d {o['mus'][1] / o['mus'][0]:.3f} mu_d {o['mus'][0]:.5f} A {np.round(o['A'], 5)}")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13011_hyper.json"), "w"), indent=1, default=float)
