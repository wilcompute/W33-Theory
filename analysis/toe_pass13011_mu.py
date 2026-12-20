"""Pass 13011, part 5.  Is the family-blind mass also a group direction?  Fix rho = mu_e/mu_d.  Directions for the blind mass (S along hypercharge, absorbed in M_u):
 rho = (3/2 m_u + m_e)/(1/2 m_u + m_d): SO(10)-singlet bare mass 5/3; B-L -1; 1/2+T3R (same as A) 1; T3R -1/2 ; plus a scan of rho with the prior p = 0.05 on coupling differences and 3% lepton theory error."""
from toe_pass13011_single import *
def j3(q):
    rho, xu, L, te, pr, LT = q; B = []
    for sg in SG:
        c0, y0, _ = quark(xu, xu * 1.08, L, sg); O = None; y = np.r_[y0, 0.]; y[7] = math.log(1.08); y[8] = np.cbrt(rho) * y0[3]; O = nudir(y, sg, 3) or (0, np.eye(3))
        def g(z):
            yy = np.r_[z[:8], np.cbrt(rho) * z[3]]; yy[7] = math.log(.5); xd = xu * math.exp(z[7]); xe = xd * math.exp(z[8]); f, R = fr(yy, xd, xe, sg, L, 3, te, O[1], LT, (xu / xd, xe / xd)); return np.r_[f, z[7] / pr, z[8] / pr], R
        try: b = least_squares(lambda z: g(z)[0], np.r_[y[:8], .06], x_scale=np.r_[.05, .05, .05, .002, .002, .004, .01, .02, .02], diff_step=1e-5, max_nfev=30)
        except Exception as e: continue
        f, R = g(b.x); _, V, k, xx = obs(R); B.append(dict(rho=rho, xu=xu, L=L, te=te, prior=pr, sg=sg, chi2=2 * b.cost, data=float((f[:13]**2).sum()), xd_xu=math.exp(b.x[7]), xe_xd=math.exp(b.x[8]), gamma=float(angs(V)[2]), res=np.round(f, 2).tolist()))
    return min(B, key=lambda b: b["chi2"]) if B else None
if __name__ == "__main__":
    LT = (LEPT, BT); J = [(r, x, 3e16, .03, .1, LT) for x in (.55,) for r in (-1.2, -1., -.9, -.8, -.7, -.5, 0, .4, .5, .55, .6, .65, .7, .8, 1., 1.667)]
    with Pool(8) as P: O = [o for o in P.imap(j3, J) if o]
    for o in O: print(f"rho {o['rho']} xu {o['xu']} chi2 {o['chi2']:.1f} data {o['data']:.1f} xd/xu {o['xd_xu']:.3f} xe/xd {o['xe_xd']:.3f} gamma {o['gamma']:.1f} res {o['res']}")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13011_mu.json"), "w"), indent=1, default=float)
