"""Pass 13006, part 6.  Universal seesaw with one shared tensor S and one shared vector a: heavy matrices M_f = mu_f + g_f S + i k_f [a]x, light masses = M_f^-1 (times v v').  Parts: zero = set one number to zero; control <seeds> = random targets."""
from toe_pass13006_shared import *
import toe_pass13006_shared as G
from scipy.optimize import least_squares
NM = ["S1", "S2", "a1", "a2", "a3", "mu_d", "k_d"]
def run(q):
    s, fixed, seed, n = q; G.INV[:] = [1, 1]; T = target(seed); rng = np.random.default_rng(s); free = [i for i in range(7) if i not in fixed]; B = []
    def f(y): x = np.zeros(7); x[free] = y; return fq(x, T)
    for _ in range(n):
        x = np.cbrt(np.r_[rng.choice([-1, 1], 5) * 10 ** rng.uniform(-6, 0, 5), rng.choice([-1, 1], 2) * 10 ** rng.uniform([-6, -2], [.3, 3])])
        try: b = least_squares(f, x[free], x_scale="jac", max_nfev=150)
        except Exception: continue
        z = np.zeros(7); z[free] = b.x; B.append((2 * b.cost, z.tolist()))
    return sorted(B)[:6]
if __name__ == "__main__":
    P = Pool(int(sys.argv[2])); np.set_printoptions(precision=4, suppress=False, linewidth=170); dst = lambda n: os.path.join(ROOT, "data", f"toe_pass13006_seesaw_{n}.json")
    if sys.argv[1] == "zero":
        O = {}
        for fx in ((), (0,), (1,), (2,), (3,), (4,), (5,)):
            R = sorted(sum(P.imap_unordered(run, [(s, fx, 0, 40) for s in range(16)]), [])); O["".join(NM[i] for i in fx) or "full"] = R[:60]; print("zero:", [NM[i] for i in fx], "chi2", round(R[0][0], 2), "params", np.array([float(sh(t)) for t in R[0][1]]), np.round(fq(np.array(R[0][1]), target(0)) if G.INV.__setitem__(slice(None), [1, 1]) is None else 0, 1), flush=True)
        json.dump(O, open(dst("zero"), "w"))
    else:
        O = {}
        for sd in range(int(sys.argv[4]) if len(sys.argv) > 4 else 1, int(sys.argv[3]) + 1): R = sorted(sum(P.imap_unordered(run, [(s, (), sd, 40) for s in range(8)]), [])); O[sd] = dict(target=target(sd)[0].tolist(), chi2=R[0][0]); print(sd, np.round(np.exp(target(sd)[0][:3]), 4), round(math.degrees(target(sd)[0][3])), "chi2", round(R[0][0], 2), flush=True)
        json.dump(O, open(dst("control" + (sys.argv[4] if len(sys.argv) > 4 else "")), "w"))
