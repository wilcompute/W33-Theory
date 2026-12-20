"""Pass 13014, part 4.  Zero-parameter lepton matrix  M_Delta = c S + s |eps|A  (c = 3, s = 1, no blind mass), A and S from the quark fit.  Prediction of m_e/m_mu, of the third eigenvalue and of the overall constant.
 (a) at v' with quark-fit errors, all relative arrow signs (only the sign of A_u A_c A_t matters);  (b) with full running, quarks fitted at L, x_d scanned;
 (c) compared with the Hermitian form 3S + i[A]x (no blind mass);  (d) look-elsewhere: forms x values of c tried against random m_e/m_mu."""
import toe_pass13011_rge as RG
from toe_pass13013_fit import *
from toe_pass13014_s4 import dt
EM = math.log(Y["m"] / Y["e"]); TM = math.log(Y["l"] / Y["m"])
def lam(S, A, c, s, kind, mu=0.):
    M = np.diag(c * S + mu).astype(complex) + s * (dt(A) if kind == "sym" else 1j * np.einsum("i,ijk->jk", A, __import__("toe_pass13006_shared").AX)); return np.sort(abs(np.linalg.eigvalsh(M)))[::-1]
def at_vp(n=300):
    from toe_pass13014_pmns import quarkfit
    import toe_pass13007_clean as Cl
    O = {}; rng = np.random.default_rng(0)
    for sg in ((1, 1), (1, -1)):
        c2, S, x, _ = quarkfit(1., sg); INV[:] = [1, 1]; b = least_squares(res, x, args=(S, "u", [1, 1], T0), x_scale="jac"); C = np.linalg.inv(b.jac.T @ b.jac); h = abs(np.linalg.eigvalsh(herm(S + sh(b.x[0]), sh(b.x[1:4])))).max()
        for kind in ("sym", "asym"):
            for sp in (1, -1):
                for c in (1, 1.5, 2, 2.5, 3, 3.5, 4):
                    f = lambda y: (lambda l: (math.log(l[0] / l[1]), math.log(l[1] / l[2]), l[0] / h))(lam(S, sh(y[1:4]) * np.array([sp, 1, 1]), c, 1., kind)); v = f(b.x); e = np.std([f(rng.multivariate_normal(b.x, C)) for _ in range(n)], 0); O[f"{sg} {kind} {sp:+d} c={c}"] = dict(lnmue=v[0], e=float(e[0]), pull=(v[0] - EM) / e[0], lntau=v[1], etau=float(e[1]), const=v[2] * Y["e"] / Y["d"])
    return O
def jr(q):
    """full running: quark fit at L with x_d, then M_Delta = r k (3S + |eps|A); k from m_e alone -> m_mu predicted; tau with direct formula"""
    RG.LEG.clear(); RG.LEG.update(FULL); xu, xd, L, sg, sp, c = q; c0, y0, _ = quark(xu, xd, L, sg); S, M = mats(y0, sg); m, mu, A, r = unpack(y0); Q = np.diag(c * S) + dt(A * np.array([sp, 1, 1])); lk = 0.
    for _ in range(6): M["e"] = (r * math.exp(lk) * Q).astype(complex); R = Run(dict(u=xu, d=xd, e=xd), M, L); ce = light(R.C["e"])[0]; lk += math.log(ce[0] / Y["e"])
    xL = R.x3["e"]; yt_ = ce[2] / math.sqrt(1 + (ce[2] / xL)**2); return dict(q=[xu, xd, L, sg, sp, c], quark=c0, k=math.exp(lk), mu_ratio=ce[1] / Y["m"], tau_lin=ce[2] / Y["l"], tau=yt_ / Y["l"], xL=xL, A=(A / m[0]).tolist())
if __name__ == "__main__":
    O = dict(vp=at_vp()); print("needed ln(m_mu/m_e) = %.3f, ln(m_tau/m_mu) = %.3f" % (EM, TM))
    for k, v in O["vp"].items():
        if abs(v["lnmue"] - EM) < .35 or "c=3" in k and "3.5" not in k: print(k, {a: round(b, 3) for a, b in v.items()})
    J = [(.55, xd, L, sg, sp, 3.) for L in (3e16, 2e17) for xd in (.02, .05, .2, .5) for sg in ((1, 1), (1, -1)) for sp in (1, -1)]
    with Pool(8) as P: O["run"] = P.map(jr, J)
    for o in O["run"]: print(o["q"], f"quark {o['quark']:.1f} overall k {o['k']:.3f}  m_mu/obs {o['mu_ratio']:.3f}  tau seesaw/obs {o['tau_lin']:.2f} with direct {o['tau']:.2f} (x_Delta {o['xL']:.4f})")
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13014_zero.json"), "w"), indent=1, default=float)
