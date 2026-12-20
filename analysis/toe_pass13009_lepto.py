"""Pass 13009, part 5.  Leptogenesis from heavy neutrino partners N with family-universal couplings.
 Y = x 1 and M_N real: Y^+Y = x^2 1, so every asymmetry (total and flavoured) is proportional to (Y^+Y)_ij = 0.  First nonzero source: the electron partner (mass x^2 v'/y_e) decouples above M_N, which leaves Y^+Y = x^2 (1 + 2 d P), d = (3/2) x^2/(16 pi^2) ln(M_E1/M_N1), P = |e><e|; in the N basis P_ij = U*_ei U_ej.
 eps_i = 1/(8 pi) sum_j Im[(Y^+Y)_ij^2]/(Y^+Y)_ii g(M_j^2/M_i^2);  eta = 0.96e-2 sum eps_i kappa_i /2 (half of the decays go to the mirror side), kappa = 0.02 (0.01 eV/m_i)^1.1 (strong washout; generous).
 Real neutrino matrix with signs; m_1 scanned; resonance kept only if splitting > width.  Needed: 6.1e-10."""
from toe_pass13008_nu import *
from toe_pass13006_lepton import ang, rot
def gl(x):
    return math.sqrt(x) * (1 / (1 - x) + 1 - (1 + x) * math.log((1 + x) / x))
def eta(U, sg, m, x, cut=0.):
    M = (x * 174.)**2 / (m * 1e-9); ME = x * x * 9e10 / Y["e"]; i1 = np.argmin(M); d = 1.5 * x * x / (16 * math.pi**2) * max(math.log(ME / M[i1]), 0); P = np.outer(U[0].conj(), U[0]); ph = np.where(sg > 0, 1, 1j); H = x * x * (np.eye(3) + 2 * d * P * np.outer(ph.conj(), ph)); tot = 0
    for i in range(3):
        e = 0
        for j in range(3):
            if i != j:
                r = (M[j] / M[i])**2
                if abs(math.log(M[j] / M[i])) < max(x * x / (8 * math.pi), cut): continue
                e += (H[i, j]**2).imag / H[i, i].real * gl(r) / (8 * math.pi)
        tot += e * min(.02 * (.01 / m[i])**1.1, .2)
    return .96e-2 * tot / 2, d
if __name__ == "__main__":
    rng = np.random.default_rng(2); out = []; t = np.array([.3039, .0224, .48]); Us = []
    for e in range(3):
        Ue = Ue_of(3., tuple(J[e][1]), J[e][2]); seen = []
        for _ in range(150):
            b = least_squares(lambda a: (ang(Ue.conj().T @ rot(a)) - t) / [.0055, .00055, .015], rng.uniform(-math.pi, math.pi, 3), method="lm")
            if b.cost > 1e-8: continue
            U = Ue.conj().T @ rot(b.x); d = round(dl(U)) % 360
            if d not in seen: seen.append(d); Us.append((e, d, U))
    grid = [(e, d, U, sg, m1) for e, d, U in Us if 180 < d < 220 for sg in itertools.product([1, -1], repeat=3) for m1 in np.geomspace(1e-4, .1, 80)]   # phases preferred by oscillation data
    for x in (.6, 1., 1.5):
        R = []
        for e, d, U, sg, m1 in grid: m = np.sqrt(m1**2 + np.array([0, 7.49e-5, 2.513e-3])); h, dd = eta(U, np.array(sg), m, x); r = min(abs(math.log(m[1] / m[0])), abs(math.log(m[2] / m[1]))); R.append((abs(h) / 6.1e-10, r, d, m1, sg))
        f = lambda c: max(([q for q in R if c(q)] or [(0,)]), key=lambda q: q[0]); g, n, z = f(lambda q: q[1] > .3), f(lambda q: True), f(lambda q: abs(q[3] - .0061) < .0005); ok = min(([q for q in R if q[0] >= 1] or [(0, 0, 0, 9.)]), key=lambda q: q[3])
        print(f"x {x}: no near-degeneracy (>35% splitting) max eta/needed {g[0]:.2g} at {g[2:]};  any {n[0]:.2g} at m1 {n[3]:.4f};  two-zero point m1 = 6 meV {z[0]:.2g};  smallest m1 that works {ok[3]:.4f} (split {ok[1]:.3f})"); out.append(dict(x=x, generic=g, any=n, twozero=z, smallest=ok))
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13009_lepto.json"), "w"), indent=1, default=float)
