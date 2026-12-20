"""Pass 13012, part 3.
 (a) Lepton leg coefficients from the general one-loop Yukawa formula  beta_Y^a = 1/2 [Y2^T Y^a + Y^a Y2] + 2 Y^b Y^a+ Y^b + ... for partner E (singlet) and for a heavy doublet pair (1,2,2), with separate N (for l_L) and N' (for l_R), and with one common N.
 (b) load of complete partner multiplets on 1/alpha_U.  (c) unification-scale running of x_e/x_d above L.  (d) N in the multiplet of U.
 (e) asymmetry of Pass 13010 with x_e different from x_n.  (f) probability of each delta_CP branch for a random real neutrino matrix.  (g) W mass on the wall."""
import sys, math, json, os, itertools
import numpy as np
from toe_pass13011_delta import *
eps = np.array([[0, 1], [-1, 0.]])
def legs(kind, common, xe, xn):
    """Weyl fields: lL(2) lR^c(2) [E, E^c | Delta(4)] N N'.  real scalars: H_L (4), H_R (4)"""
    nF = 4 + (2 if kind == "E" else 4) + 2; Ys = np.zeros((8, nF, nF), complex); N, Np = nF - 2, (nF - 2 if common else nF - 1)
    def add(f1, f2, s, i, conj, c):   # coupling c f1 f2 H_i or H_i^*
        for k, z in ((0, 1.), (1, -1j if conj else 1j)): Ys[4 * s + 2 * i + k, f1, f2] += c * z / math.sqrt(2); Ys[4 * s + 2 * i + k, f2, f1] += c * z / math.sqrt(2)
    for i in range(2):
        for j in range(2):
            if eps[i, j]: add(i, N, 0, j, False, xn * eps[i, j]); add(2 + i, Np, 1, j, False, xn * eps[i, j])     # l_L H_L N, l_R^c H_R N'
        if kind == "E": add(i, 5, 0, i, True, xe); add(2 + i, 4, 1, i, True, xe)                               # l_L H_L^* E^c, l_R^c H_R^* E
        else:
            for a in range(2): add(i, 4 + 2 * i + a, 1, a, False, xe); add(2 + a, 4 + 2 * i + a, 0, i, False, xe)  # l_L H_R Delta, l_R^c H_L Delta
    Y2 = sum(Y.conj().T @ Y for Y in Ys); leg = Y2[0, 0].real / 2; V = [2 * sum(Yb @ Ya.conj().T @ Yb for Yb in Ys) for Ya in Ys]
    if kind == "E": a, f = 0, 5
    else: a, f = 4, 4
    return leg, (V[a][0, f] / Ys[a][0, f]).real
def lep(x_e, x_n, sols, Fr):
    import toe_pass13010_rates as R
    best = 0
    for e, d, U in sols:
        if not 180 < d < 220: continue
        for m1 in (.001, .003, .0061, .01, .02, .03, .05):
            m = np.sqrt(m1**2 + np.array([0, 7.49e-5, 2.513e-3])); M = (x_n * 174.)**2 / (m * 1e-9); ME = x_e**2 * 9e10 / R.Y["e"]; P = np.outer(U[0].conj(), U[0]); K = [R.kappa(m[i], M[i], 5e15) for i in range(3)]
            for sg in itertools.product([1, -1], repeat=3):
                ph = np.where(np.array(sg) > 0, 1, 1j); Pp = P * np.outer(ph.conj(), ph); D = np.zeros(3)
                for i in range(3):
                    for k in range(3):
                        if i != k and abs(math.log(M[k] / M[i])) > x_n**2 / (8 * math.pi): d_ = 1.5 * x_e**2 / (16 * math.pi**2) * max(math.log(ME / max(M[i], M[k])), 0); D[i] += x_n**2 * ((2 * d_ * Pp[i, k])**2).imag * R.gl((M[k] / M[i])**2) / (8 * math.pi)
                best = max(best, abs(.96e-2 * Fr * float(np.abs(U[0])**2 @ (D * K))) / 6.1e-10)
    return best
def wall(g2, gk=1., R=6., h=.005):
    """lightest W-type mode: -(p A')' + e^{2A} g2 a_L^2 A = m^2 f A on the warped wall of warped_wall.py; a_L = (1 - tanh x)/2 in the left vacuum; gauge profile f = sech^4 x"""
    from scipy.linalg import eigh_tridiagonal
    x = np.arange(-R + h / 2, R, h); e2A = np.exp(-gk * (4 * (np.logaddexp(x, -x) - math.log(2)) + np.tanh(x)**2) / 9); f = 1 / np.cosh(x)**4; p = e2A * f; q = e2A * g2 * ((1 - np.tanh(x)) / 2)**2; fl = 2 * p[:-1] * p[1:] / (p[:-1] + p[1:]) / h**2
    return eigh_tridiagonal((np.r_[fl, 0] + np.r_[0, fl] + q) / f, -fl / np.sqrt(f[:-1] * f[1:]), select="i", select_range=(0, 1), eigvals_only=True)
if __name__ == "__main__":
    if sys.argv[1:] == ["wall"]: [print(g, np.sqrt(np.maximum(wall(g), 0))) for g in (1e-6, 1e-4, 1e-2, .1, 1.)]; sys.exit()
    O = {}
    for k in ("E", "doublet"):
        for c in (False, True):
            l0, v0 = legs(k, c, 1., 0.); l1, v1 = legs(k, c, 1., 1.); O[f"leg {k} common={c}"] = [l0, v0, l1 - l0, v1 - v0]; print(f"{k}, one common N: {c}: doublet leg {l0:.2f} x_e^2 + {l1 - l0:.2f} x_n^2, vertex {v0:.2f} x_e^2 + {v1 - v0:.2f} x_n^2 -> neutrino total {l1 - l0 + v1 - v0:+.2f}")
    MU = 3e16; avail = 2 * math.pi * 40
    for x in (.55, 1.):
        L = lambda k, r=1.: max(0, math.log(MU / (x * x * 9e10 / Y[k]))); up = sum(map(L, "uct")); dn = sum(map(L, "dsb")); le = sum(map(L, "eml")); T = {"10 for (D, doublet), 45 for U": 2/3 * (1 * dn + 8 * up), "Dirac copies of both": 4/3 * (dn + 8 * up), "120 for (D, E), 45 for U": 2/3 * (28 * (dn + le) / 2 + 8 * up), "Dirac 120 and 45": 4/3 * (28 * (dn + le) / 2 + 8 * up)}
        O[f"load {x}"] = T; print("x", x, "load in 2 pi/alpha, available about", round(avail), {k: round(v) for k, v in T.items()})
    g3, gX = .26, .40; s = (8 * g3 + 5/12 * gX - 15/4 * gX) / (16 * math.pi**2); O["xe_xd per decade"] = s * math.log(10); print("running from a higher scale down to L changes x_e/x_d by %.3f per decade (needed +0.07 to +0.11)" % (-s * math.log(10)))
    o = [o for o in json.load(open(os.path.join(ROOT, "data", "toe_pass13012_ten.json"))) if o["ae"] == [.5, -1.5] and o["xn"] == 1.4 and o["xd"] == .5 and o["L"] == 2e17][0]; rho = o["rho"]; M1 = math.exp(o["y"][0]); mud = sh(o["y"][3]) * M1; mu_u = abs(mud * (1 - rho) / 2); mu = (3 - rho) / 2 * abs(mud) * o["r"]; O["blind"] = dict(rho=rho, mu_u=mu_u, mu_de=mu, ratio=mu_u / mu, mnu_eV=o["xn"]**2 * 3.03e13 / mu_u)
    print(f"blind masses: D and E {mu:.2e} GeV, U {mu_u:.2e} GeV (ratio {mu_u / mu:.2f}); N with the blind mass of U: degenerate neutrinos of {O['blind']['mnu_eV']:.1f} eV (excluded)")
    import toe_pass13010_rates as R
    S = R.solutions(); Fr = R.fraction(); O["lepto"] = {f"{a},{b}": lep(a, b, S, Fr) for a, b in ((1., 1.), (.5, 1.), (.5, 1.3), (.7, 1.3), (1., 1.3))}; print("asymmetry / observed, best case, for (x_e, x_n):", {k: round(v, 3) for k, v in O["lepto"].items()})
    h = [q for q in json.load(open(os.path.join(ROOT, "data", "toe_pass13011_hyper.json"))) if q["r0"] == .5 and q["xu"] == .55 and q["prior"] == .1 and q["L"] == 2e17][0]; U = Ue(h); rng = np.random.default_rng(1); n = 4000000; Q = rng.normal(size=(n, 4)); Q /= np.linalg.norm(Q, axis=1)[:, None]; a, b, c, d = Q.T
    Om = np.array([[a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c)], [2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b)], [2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d]]).transpose(2, 0, 1); V = np.einsum("ji,njk->nik", U.conj(), Om); A = abs(V)**2; s13 = A[:, 0, 2]; s12 = A[:, 0, 1] / (1 - s13); s23 = A[:, 1, 2] / (1 - s13)
    ok = (abs(s13 - .0224) < .003) & (abs(s12 - .304) < .03) & (abs(s23 - .5) < .08); J = (V[:, 0, 0] * V[:, 1, 1] * V[:, 0, 1].conj() * V[:, 1, 0].conj()); w = V[ok]; dl_ = np.array([dl(v) % 360 for v in w]); e = [0, 20, 90, 155, 180, 205, 270, 340, 360]; H_ = np.histogram(dl_, bins=e)[0]; O["delta"] = dict(n=int(ok.sum()), frac=float(ok.mean()), bins=e, p=(H_ / H_.sum()).tolist()); print("random real neutrino matrix: fraction with the observed angles %.1e, delta distribution:" % ok.mean(), {f"{p}-{q}": round(float(z), 2) for p, q, z in zip(e, e[1:], H_ / H_.sum())}, "n", int(ok.sum()))
    O["wall"] = {str(g): np.sqrt(np.maximum(wall(g), 0)).tolist() for g in (1e-6, 1e-4, 1e-2, .1, 1., 4.)}; O["wall_R"] = {str(r): np.sqrt(np.maximum(wall(.1, R=r), 0)).tolist() for r in (5., 6., 7.)}; print("box check at g^2 = 0.1:", O["wall_R"]); print("wall: sqrt(m^2) of the two lowest W-type modes against bulk g^2 (wall width = 1):", {k: np.round(v, 4).tolist() for k, v in O["wall"].items()})
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13012_rest.json"), "w"), indent=1, default=float)
