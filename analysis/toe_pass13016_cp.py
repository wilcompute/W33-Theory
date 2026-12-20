"""Pass 13016, part 2.  One lepton CP source: the dimension-5 coupling psi Sigma X45 phi turns the family-universal coupling into X = 1 - i eta [a^]_x for l and X* for l^c (B-L = -1, +1; same arrow direction).
   M_nu = X M0 X^T,  Y_nu = k v' X G_S X^+,  M_R = k v'^2 X* G X^+,  G = G_S + 1/2 M_T^-1, G_S = 3/4 S^-1, k = y_u/(2 v' eta_QCD).
 For every eta the triplet numbers are refitted to the angles; then delta and the asymmetry of the three nu_R (Covi-Roulet-Vissani loop, unflavoured, washout by all lighter states) are related."""
from toe_pass13015_nu import *
def parts(p, Ls, Q, eta, sgnB=1):
    a = Ls["A"] / np.linalg.norm(Ls["A"]); B = np.array([[0, a[2], -a[1]], [-a[2], 0, a[0]], [a[1], -a[0], 0]]); X = np.eye(3) - 1j * eta * sgnB * B; MT = p[0] * np.eye(3) + p[1] * np.diag(Ls["S"]) + p[2] * Q; GS = .75 * np.diag(1 / Ls["S"]); G = GS + .5 * np.linalg.inv(MT); E = np.diag([1, 1, Ls["eps"]]) @ Ls["U"].T; M0 = .5 * np.linalg.inv(MT) + np.linalg.inv(4/3 * np.diag(Ls["S"]) + 2 * MT); return E @ X @ M0 @ X.T @ E.T, E @ X @ GS @ X.conj().T, X.conj() @ G @ X.conj().T
def pm(M):
    H = M @ M.conj().T; w, V = np.linalg.eigh(H); w = np.sqrt(np.maximum(w, 0)); a = abs(V)**2; s13 = a[0, 2]; s12 = a[0, 1] / (1 - s13); s23 = a[1, 2] / (1 - s13); J = (V[0, 0] * V[1, 1] * V[0, 1].conj() * V[1, 0].conj()).imag; c = math.sqrt(max(s12 * (1 - s12) * s23 * (1 - s23) * s13, 1e-300)) * (1 - s13); sd = J / c; cd = (a[1, 0] - s12 * (1 - s23) - (1 - s12) * s23 * s13) / (2 * math.sqrt(max(s12 * (1 - s12) * s23 * (1 - s23) * s13, 1e-300))); return np.array([s12, s13, s23]), math.sqrt(max((w[1]**2 - w[0]**2) / (w[2]**2 - w[0]**2), 0)), math.degrees(math.atan2(sd, cd)) % 360, w
def asym(p, Ls, Q, eta):
    M, Yn, MR = parts(p, Ls, Q, eta); ob, r, d, w = pm(M); m3 = math.sqrt(2.513e-3 / (1 - (w[0] / w[2])**2)) * 1.25e-9; kap = m3 / (174.**2 * w[2]); vp = Y["u"] / (2 * 1.5 * kap); Yn, MR = kap * vp * Yn, kap * vp**2 * MR; H = MR @ MR.conj().T; e, V = np.linalg.eigh(H); D = V.conj().T @ MR @ V.conj(); ph = np.diag(np.exp(.5j * np.angle(np.diag(D)))); W = V @ ph; m = np.sqrt(e)      # MR = W diag(m) W^T
    h = Yn @ W.conj(); K = h.conj().T @ h; eps = []; mt = [K[i, i].real * 174.**2 / m[i] * 1e9 for i in range(3)]
    f = lambda x: math.sqrt(x) * (1 / (1 - x) + 1 - (1 + x) * math.log(1 + 1 / x))
    for i in range(3): eps.append(sum((K[i, j]**2).imag * f((m[j] / m[i])**2) for j in range(3) if j != i) / (8 * math.pi * K[i, i].real))
    YB = 0.
    for i in range(3):
        kp = 1 / (8.3 / max(mt[i], 1e-9) * 1e-3 * 1e0 + (max(mt[i], 1e-9) * 1e3 / .55 * 1e-0 / 1e0 / 1e0)**1.16 * 1e-0) if False else .3 * (.55e-3 / max(mt[i], .55e-3))**1.16; wash = 1.
        for j in range(i): wash *= math.exp(-3 * math.pi / 8 * mt[j] / 1.08e-3 * 0 if False else -3 * math.pi / 8 * mt[j] / 1.08e-3 * abs(np.vdot(h[:, j], h[:, i]))**2 / (K[i, i].real * K[j, j].real))   # only the component of l_i along l_j is washed out
        YB += eps[i] * kp * wash
    return dict(delta=d, ob=ob.tolist(), ratio=r, vprime=vp, MR=m.tolist(), eps=eps, mtilde=mt, eta_B=.96e-2 * YB / 6.1e-10)
def refit(p, Ls, Q, eta):
    u0 = np.arcsinh(np.array(p) / 1e-7)
    def f(u): ob, r, d, w = pm(parts(1e-7 * np.sinh(u), Ls, Q, eta)[0]); return np.r_[(ob - E5[0]) / E5[1], (r - RM[0]) / RM[1]]
    b = least_squares(f, u0, max_nfev=200); return (1e-7 * np.sinh(b.x)).tolist(), 2 * b.cost
if __name__ == "__main__":
    C = json.load(open(os.path.join(ROOT, "data", "toe_pass13015_checks.json")))["sol"]; O = {}
    for z in C:
        i = int(z["branch"][0]); Ls = leptonside(i); Q = forms(Ls)[z["branch"][2:]]; Q = Q / np.abs(Q).max(); p = z["p"]; print("branch", z["branch"], "delta", z["delta"], "v' %.1e" % z["vprime"]); L = []
        for sg in (1, -1):
            q = p
            for eta in (.001, .003, .01, .03, .1, .2, .3, .5):
                try: q, c = refit(q, Ls, Q, sg * eta); o = asym(q, Ls, Q, sg * eta)
                except Exception as e: break
                o.update(eta=sg * eta, chi2=c); L.append(o)
                if c < 8: print(f"   eta {sg * eta:+.3f} chi2 {c:.1f} delta {o['delta']:.1f} v' {o['vprime']:.1e} M_R {['%.1e' % x for x in o['MR']]} eps {['%.1e' % x for x in o['eps']]} m~ (meV) {[round(x * 1e3, 2) for x in o['mtilde']]} asymmetry/observed {o['eta_B']:+.2g}")
        O[z["branch"]] = L
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13016_cp.json"), "w"), indent=1, default=float)
