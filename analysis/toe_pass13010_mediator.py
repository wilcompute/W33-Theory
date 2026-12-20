"""Pass 13010, part 4.  Complete model: every partner F_f (family triplet, f = d, e) couples to three family singlets chi_a through the vectors v_a; singlet mass matrix m_f = [[a, -i s, 0], [i s, a, 0], [0, 0, a]] (s from ONE real CP-odd scalar).  Integrating chi out: M_f = mu_f + V m_f^-1 V^T.  Up: s = 0, M_u = V V^T (normalization).
 All blocks Hermitian: theta = 0 at tree level.  Differences from M_d = S + mu + i[A]x: the v1, v2 part changes weight.
 Parameters d: mu, 1/a, s/a, O (3 angles) = 6 (minus 1 overall scale) for 6 observables.  With leptons: a_e = c a_d, s_e = s_d or c' s_d, mu_e, same constant: 3 more observables, 1 more number.  Also the variant where V couples as in M = mu + V(h)V^T with h_f = c_f + i alpha J3 (pass 13009), realized by mass-independent coupling: for comparison."""
from toe_pass13007_joint import *
from scipy.spatial.transform import Rotation as Rn
from toe_pass13006_shared import obsq, INV
def Md(S, mu, ia, t, R): # ia = 1/a, t = s/a ; signs of S allowed
    V = np.sqrt(np.abs(S))[:, None] * R; h = np.zeros((3, 3), complex); D = 1 - t * t; h[0, 0] = h[1, 1] = 1 / D; h[0, 1] = 1j * t / D; h[1, 0] = -1j * t / D; h[2, 2] = 1; return mu * np.eye(3) + ia * V @ h @ V.T
def fit(lept, te, seed, n=40):
    rng = np.random.default_rng(seed); S = S0((1, 1)); B = []
    def f(y):
        R = Rn.from_rotvec(y[3:6]).as_matrix(); M = Md(S, sh(y[0]), 1., sh(y[1]), R); INV[:] = [1, 1]; r = obsq(np.diag(S).astype(complex), M, T0)[0][2:]
        if not lept: return np.r_[r, 0 * y[2]]
        c, cs = lept; e = ev(Md(S, sh(y[6]), 1 / c, sh(y[1]) * cs / c, R)); d = ev(M); return np.r_[r, (np.diff(np.log(e)) - LEPT) / te, (math.log(e[2] / d[2]) - BT) / math.hypot(te, .012)]
    for _ in range(n):
        y = np.r_[np.cbrt([rng.choice([-1, 1]) * 10 ** rng.uniform(-4, -2), 10 ** rng.uniform(-1, 1.5)]), 0, rng.normal(size=3) * 1.5, np.cbrt(rng.choice([-1, 1]) * 10 ** rng.uniform(-4.5, -1.5))]
        try: b = least_squares(f, y[: 7 if lept else 6], x_scale="jac", max_nfev=150)
        except Exception: continue
        B.append((2 * b.cost, b.x.tolist(), np.round(b.fun, 1).tolist()))
    return sorted(B)[:2]
def run(q): return q, fit(*q)
if __name__ == "__main__":
    from multiprocessing import Pool
    Qs = [(None, 0., s) for s in range(4)] + [((c, cs), .03, s) for c in (1 / 3, 1., 2., 3., 1.5) for cs in (1., 3., 1 / 3) for s in range(3)]
    with Pool(8) as P: A = P.map(run, Qs, chunksize=1)
    O = {}
    for (l, te, s), B in A: O.setdefault(str(l), []).extend(B)
    for k in O: O[k].sort()
    for k in sorted(O, key=lambda k: O[k][0][0]): b = O[k][0]; print("lepton factors (a, s):", k, "chi2 %.2f" % b[0], "mu %.4g s/a %.3g" % (sh(b[1][0]), sh(b[1][1])), b[2])
    json.dump(O, open(os.path.join(ROOT, "data", "toe_pass13010_mediator.json"), "w"), indent=1)
