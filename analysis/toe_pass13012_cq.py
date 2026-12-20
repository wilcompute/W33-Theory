"""Pass 13012, part 6.  Full SO(10) pattern: x_d = x_e at L (one pair of 10 per family), real 45 for the up partner.  The 45 also contains a quark doublet Q with q_L3 H_R Q (Hall-Harigaya 1905.12722, eq. 29-32): the light q_L3 is reduced by cQ = mQ / sqrt(mQ^2 + xQ^2 v'^2), one-sided.  m_b falls by cQ, m_tau does not.  cQ is one number replacing x_e/x_d.
 Left light doublet: Y_d = K C_d, K = diag(1, 1, cQ) in the basis of the up partners.  Lepton leg of a heavy doublet (K_e + K_n/2).  The up masses are fitted, so their change is absorbed."""
import toe_pass13011_rge as RG
from toe_pass13011_single import *
def resid(y, x, xn, L, sg, te, O, c, cQ, full=False):
    RG.AE[:] = (1., .5); S, M = mats(y, sg); m, mu, A, r = unpack(y); M["e"] = r * herm(c * S + sh(y[8]) * m[0], A); R = Run(dict(u=x[0], d=x[1], e=x[2]), M, L, nu=(xn, xn**2 * 3.03e13 / MNU, O)); K = np.diag([1, 1, cQ]); out = []; U = {}
    for f in "ud":
        u, s, vh = np.linalg.svd(K @ R.C[f]); o = np.argsort(s); s, u = s[o], u[:, o]; U[f] = u; out.append(s)
    su, sd = out; kt = 1 / math.sqrt(1 + (su[2] / R.x3["u"])**2); V = U["u"].conj().T @ U["d"]; a = abs(V); v, W = T0; cc = math.sqrt(1 - a[0, 2]**2); g = np.angle(-V[0, 0] * V[0, 2].conj() * V[1, 2] * V[1, 0].conj() * np.exp(-1j * v[3])); lu, ld = np.log(su), np.log(sd)
    q = np.r_[(np.array([lu[1] - lu[0], lu[2] + math.log(kt) - lu[1], ld[1] - ld[0], ld[2] - ld[1]]) - LM) / SM, W @ np.array([math.log(a[0, 1] / cc) - v[0], math.log(a[1, 2] / cc) - v[1], math.log(a[0, 2]) - v[2], g]), math.log(su[2] * kt / YT) / .01, math.log(sd[2] / YB) / .012]
    e = light(R.C["e"])[0]; f = np.r_[q, (np.diff(np.log(e)) - LEPT) / te, (math.log(e[2] / sd[2]) - BT) / math.hypot(te, .012)]; return (f, V, R) if full else f
def jq(q):
    xu, xd, xn, L, te, c, fixed = q; B = []
    sg = (1, 1); c0, y0, _ = quark(xu, xd, L, sg); m, mu, A, r = unpack(y0); S, _ = mats(y0, sg); O = None
    for rho in (.63, -.86):
        y = np.r_[y0, np.cbrt(rho) * y0[3]]; n = nudir(y, sg, c)
        if n is None: continue
        for k0 in ((fixed,) if fixed else (.95, .8)):
            z0 = y if fixed else np.r_[y, k0]; f = lambda z: resid(z[:9], (xu, xd, xd), xn, L, sg, te, n[1], c, fixed or z[9])
            try: b = least_squares(f, z0, x_scale=np.r_[.05, .05, .05, .002, .002, .004, .01, .05, .003, [] if fixed else .03], diff_step=1e-5, max_nfev=40)
            except Exception as e: continue
            fr_, V, R = resid(b.x[:9], (xu, xd, xd), xn, L, sg, te, n[1], c, fixed or b.x[9], True); B.append(dict(xu=xu, xd=xd, xn=xn, L=L, te=te, c=c, cQ=float(fixed or b.x[9]), chi2=2 * b.cost, Vus=abs(V[0, 1]), abg=angs(V).tolist(), r=math.exp(b.x[7]), rho=sh(b.x[8]) / sh(b.x[3]), res=np.round(fr_, 2).tolist(), y=b.x.tolist()))
    return min(B, key=lambda b: b["chi2"]) if B else None
if __name__ == "__main__":
    J = [(.55, xd, .3, L, .01, 3., None) for L in (3e16, 2e17) for xd in (.2, .4, .6)] + [(.55, .3, .3, 3e16, .01, 3., k) for k in (1., .95, .9, .85, .8, .75, .7)] + [(.55, .3, .3, 3e16, .01, c, None) for c in (2.5, 2.8, 2.9, 3.1, 3.2, 3.5)]
    with Pool(8) as P: O = [o for o in P.imap(jq, J) if o]
    for o in O: print(f"c {o['c']} L {o['L']:.0e} xd=xe {o['xd']} cQ {o['cQ']:.3f} chi2 {o['chi2']:.1f} Vus {o['Vus']:.4f} abg {np.round(o['abg'], 1)} r {o['r']:.3f} rho {o['rho']:.2f} res {o['res']}")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13012_cq.json"), "w"), indent=1, default=float)
