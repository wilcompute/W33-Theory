"""Pass 13007, part 5.  Quark-lepton factor.  M_d = S + mu_d + i[A]x, M_e = r (c S + mu_e + i s [A]x), light = inverse, same seesaw scale for r = 1.
 For every pair of small factors (c, s): best mu_e, chi2 of the two lepton mass ratios (theory error 3% plus quark parameter errors) and the implied m_tau/m_b.  Then how often random lepton masses do as well."""
from toe_pass13007_predict import *
from toe_pass13005_common import Y
import itertools
LEPT = np.log([Y["m"] / Y["e"], Y["l"] / Y["m"]]); BT = math.log(Y["l"] / Y["b"])
def ev(H): w = np.abs(1 / np.linalg.eigvalsh(H)); return np.sort(w)
def lep(S, x, c, s): return lambda mu: herm(c * S + mu, s * sh(x[1:4]))
def solve_free(S, x):   # exact (mu_e, s) for c = 1, all solutions
    O = []; rng = np.random.default_rng(5)
    for _ in range(300):
        b = least_squares(lambda y: np.diff(np.log(ev(herm(S + sh(y[0]), sh(y[1]) * sh(x[1:4]))))) - LEPT, np.cbrt([rng.choice([-1, 1]) * 10 ** rng.uniform(-6, 0), 10 ** rng.uniform(-1.5, 1)]), x_scale="jac", max_nfev=80)
        if b.cost < 1e-14:
            m, s = sh(b.x[0]), abs(sh(b.x[1])); e = ev(herm(S + m, s * sh(x[1:4])))[2] / ev(herm(S + sh(x[0]), sh(x[1:4])))[2]
            if not any(abs(s - o[1]) < 1e-4 and abs(m - o[0]) < 1e-6 for o in O): O.append((m, s, e))
    return sorted(O)
if __name__ == "__main__":
    np.set_printoptions(precision=4, suppress=True, linewidth=170); B = json.load(open(os.path.join(ROOT, "data", "toe_pass13007_clean_variants.json")))["('u', (1, 1))"]; x0 = np.cbrt(B[0][3]); out = {}
    print("needed: m_tau/m_b", math.exp(BT), "m_mu/m_s", Y["m"] / Y["s"], "m_e/m_d", Y["e"] / Y["d"])
    for sg in itertools.product([1, -1], [1, -1]):
        S = S0(sg); b = least_squares(res, x0, args=(S, "u", [1, 1], T0), x_scale="jac"); 
        if 2 * b.cost > 9: print(sg, "quark chi2", 2 * b.cost); continue
        C = np.linalg.inv(b.jac.T @ b.jac); rng = np.random.default_rng(1); F = solve_free(S, b.x); print("signs", sg, "quark chi2 %.2f" % (2 * b.cost))
        for m, s, e in F:
            z = []
            for _ in range(60):
                y = rng.multivariate_normal(b.x, C); q = least_squares(lambda t: np.diff(np.log(ev(herm(S + sh(t[0]), sh(t[1]) * sh(y[1:4]))))) - LEPT, np.cbrt([m, s]), x_scale="jac")
                if q.cost < 1e-12: z.append(abs(sh(q.x[1])))
            print(f"   mu_e/mu_d {m / sh(b.x[0]):.4f}  s/c = {s:.4f} +- {np.std(z):.4f}   c = {1 / s:.3f} at equal A   m_tau/m_b at same scale: equal S {e:.3f}, equal A {e * s:.3f}"); out.setdefault(str(sg), []).append([m / sh(b.x[0]), s, float(np.std(z)), e, e * s])
    json.dump(out, open(os.path.join(ROOT, "data", "toe_pass13007_unify.json"), "w"), indent=1)
