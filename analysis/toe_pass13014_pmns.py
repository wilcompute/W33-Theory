"""Pass 13014, part 2.  One matrix set for quarks, leptons and neutrinos (SO(10), one real 10 and one real 45 per family, phi in 16).
 Exact mixing with the partners (couplings x proportional to 1):  y = C / sqrt(1 + (C/x)^2),  C = x^2 v'/M;  light doublet keeps the fraction N = a / sqrt(1 + a^2), a = M/(x v').
   up      : C_u = diag(y_u, y_c, Y3)  in the basis of S,  Y3 = y_t / sqrt(1 - y_t^2/x_u^2)
   down    : M_D = S + mu_d + i[A]x ;  y_b direct-corrected with x_D = rx x_Delta
   lepton  : M_Delta = c S + mu_e + t v v^T (real) ; y_e, y_mu seesaw, tau direct: x_Delta = y_tau / sqrt(1 - eps^2), N = diag(1, 1, eps) in its eigenbasis
   neutrino: M_nu = k E (U_e^T C_u U_e) E, E = diag(1, 1, eps);   k = 0.4 v^2/(eta v')   -> real, so delta = 0 or 180.
 After the quark fit the free numbers are eps and k (plus discrete branches) for theta_12, theta_13, theta_23, Dm21/Dm31, Dm31: 3 predictions and delta."""
from toe_pass13007_predict import *
from scipy.optimize import brentq
E5 = (np.array([.3039, .0224, .48]), np.array([.0118, .00055, .03]))
RM = (math.sqrt(7.49e-5 / 2.513e-3), .004)
def quarkfit(bf, sg, n=1, x0=None, lm=None):
    """bf = C_b / y_b: the seesaw value of m_b entering the matrix"""
    L_ = np.array(LM) + np.array([0, 0, 0, math.log(bf)]); import toe_pass13006_shared as Sh
    S = diag(np.array(sg, float), "u", 1, L_)
    def f(x): INV[:] = [1, 1]; r = obsq(*model(x, S, "u", [1, 1]), T0)[0].copy(); r[3] -= math.log(bf) / SM[3]; return r[[2, 3, 4, 5, 6, 7]]
    X = np.cbrt(json.load(open(os.path.join(ROOT, "data", "toe_pass13007_clean_variants.json")))["('u', (1, 1))"][0][3]); b = least_squares(f, X, x_scale="jac"); return 2 * b.cost, S, b.x, f(b.x)
def herm3(x): return None
def eigs(M): w, U = np.linalg.eigh(M); o = np.argsort(-abs(w)); return w[o], U[:, o]        # heavy first = e, mu, tau
def lepton_branches(S, v, tgt, rng, n=60):
    """all (c, mu, t) with |eigenvalues| = tgt (e, mu, tau order)"""
    O = []; P = np.outer(v, v)
    for sg in itertools.product([1, -1], repeat=3):
        if sg[0] < 0: continue
        T = np.array(sg) * tgt; s1, s2, s3 = T.sum(), T[0] * T[1] + T[0] * T[2] + T[1] * T[2], T.prod(); Sd = np.diag(S)
        def F(p): M = p[0] * Sd + p[1] * np.eye(3) + p[2] * P; w = np.linalg.eigvalsh(M); w = w[np.argsort(-abs(w))]; return np.r_[np.arcsinh(w / (tgt * 1e-3)) - np.arcsinh(T / (tgt * 1e-3))]
        for _ in range(n):
            p0 = [rng.uniform(-4, 4) * tgt[0], rng.choice([-1, 1]) * tgt[1] * 10 ** rng.uniform(-2, 1), rng.choice([-1, 1]) * tgt[1] * 10 ** rng.uniform(-2, 2.)]
            try: b = least_squares(F, p0, x_scale=np.abs(p0) + 1e-9, max_nfev=80)
            except Exception: continue
            if b.cost < 1e-14 and not any(np.allclose(b.x, q, rtol=1e-4) for q in O): O.append(b.x)
    return O
def nuobs(Ue, Cu, eps):
    E = np.diag([1, 1, eps]); M = E @ Ue.T @ np.diag(Cu) @ Ue @ E; w, V = np.linalg.eigh(M); o = np.argsort(abs(w)); w, V = w[o], V[:, o]; a = V**2; s13 = a[0, 2]; return np.array([a[0, 1] / (1 - s13), s13, a[1, 2] / (1 - s13)]), abs(w), V, w
def chi(ob, w): t = (ob - E5[0]) / E5[1]; r = math.sqrt(max(w[1]**2 - w[0]**2, 0) / (w[2]**2 - w[0]**2)); return float((t**2).sum() + ((r - RM[0]) / RM[1])**2), r
def scan(q):
    rx, xu, sg, et = q; rng = np.random.default_rng(3); yt = .5108; Y3 = yt / math.sqrt(1 - (yt / xu)**2); Cu = np.array([Y["u"], Y["c"], Y3]); best = []; xD = rx * Y["l"]
    if xD <= Y["b"]: return q, []
    a = Y["b"] / xD; bf = 1 / math.sqrt(1 - a * a); c2, S, x, res_ = quarkfit(bf, sg); A = sh(x[1:4]); v = A / np.linalg.norm(A); Sn = np.abs(S) / np.abs(S)[0]; h = np.sort(abs(np.linalg.eigvalsh(herm(S + sh(x[0]), A))))[::-1]; kD = Y["d"] * h[0]; kL = kD / et    # y_lin = k / eig
    for eps in np.geomspace(.004, .8, 40):
        xL = Y["l"] / math.sqrt(1 - eps**2); Ct = xL * math.sqrt(1 - eps**2) / eps; tgt = np.array([kL / Y["e"], kL / Y["m"], kL / Ct])
        for p in lepton_branches(S, v, tgt, rng, 12):
            M = p[0] * np.diag(S) + p[1] * np.eye(3) + p[2] * np.outer(v, v); w, U = eigs(M); ob, m, V, _ = nuobs(U, Cu, eps); c, r = chi(ob, m); best.append((c, eps, p.tolist(), ob.tolist(), r, (math.sqrt(2.513e-3) / math.sqrt(m[2]**2 - m[0]**2)), c2))
    best.sort(key=lambda z: z[0]); return q, best[:6]
if __name__ == "__main__":
    J = [(rx, xu, sg, et) for rx in (1., 1.3, 1.6, 2.) for xu in (.56, .8) for sg in ((1, 1), (1, -1)) for et in (1., 1.7)]
    with Pool(8) as P: R = P.map(scan, J, chunksize=1)
    A = []
    for q, b in R:
        for z in b[:1]: A.append((q, z)); print(f"x_D/x_Delta {q[0]} x_u {q[1]} signs {q[2]} QCD ratio {q[3]}: quark chi2 {z[6]:.1f} | nu chi2 {z[0]:.1f} eps {z[1]:.3f} c,mu,t {np.round(z[2], 5)} s12,s13,s23 {np.round(z[3], 3)} mass ratio {z[4]:.3f} (0.173) k {z[5]:.1f} eV -> v' {.4 * 174.**2 * 1e9 / (z[5] * 1.25):.1e}/eta")
    json.dump(A, open(os.path.join(ROOT, "data", "toe_pass13014_pmns.json"), "w"), indent=1, default=float)
