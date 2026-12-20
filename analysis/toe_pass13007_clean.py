"""Pass 13007, part 2.  The vector drops out of one quark type.  Up matrix real (diagonal in its own basis), M_d = M_u + mu + i[A]x up to scale: 4 numbers (mu, A) for 6 observables (m_d/m_s, m_s/m_b, CKM).
 Variants: role (u or d is the real one) x heavy/direct for each: 8.  Parts: variants | control n | predict | free"""
from toe_pass13006_shared import herm, sh, obsq, INV
from toe_pass13005_common import *
from toe_pass13006_texture import target, LM, SM
from scipy.optimize import least_squares
from multiprocessing import Pool
import itertools
def diag(sg, real, inv, lm=LM):   # S from the masses of the real quark type
    l = lm[:2] if real == "u" else lm[2:]; m = np.array([math.exp(-l[0] - l[1]), math.exp(-l[1]), 1.]); m = 1 / m if inv else m; return m / abs(m).max() * np.r_[sg, 1.] if not inv else (m / m.max()) * np.r_[1., sg]
def model(x, S, real, iv):
    INV[:] = iv; a = herm(np.zeros(3), np.zeros(3)) + np.diag(S); b = herm(S + sh(x[0]), sh(np.asarray(x[1:4]))); return (a, b) if real == "u" else (b, a)
def res(x, S, real, iv, T): r = obsq(*model(x, S, real, iv), T)[0]; return r[[2, 3, 4, 5, 6, 7]] if real == "u" else r[[0, 1, 4, 5, 6, 7]]
def fit(T, real, iv, seed, n=40, keep=1):
    rng = np.random.default_rng(seed); B = []
    for sg in itertools.product([1, -1], [1, -1]):
        S = diag(np.array(sg, float), real, iv[0 if real == "u" else 1])
        for _ in range(n):
            x = np.cbrt(rng.choice([-1, 1], 4) * 10 ** rng.uniform([-6, -4, -4, -4], [1, 1.5, 1.5, 1.5]))
            try: b = least_squares(res, x, args=(S, real, iv, T), x_scale="jac", max_nfev=120)
            except Exception: continue
            B.append((2 * b.cost, sg, S.tolist(), sh(b.x).tolist()))
    return sorted(B)[:keep]
V = [(r, iv) for r in "ud" for iv in itertools.product([1, 0], [1, 0])]
def job(q): T = target(q[0]); return q, fit(T, *V[q[1]], q[2], n=q[3], keep=q[4])
if __name__ == "__main__":
    np.set_printoptions(precision=5, suppress=True, linewidth=170); P = Pool(8); p = sys.argv[1]; dst = lambda n: os.path.join(ROOT, "data", f"toe_pass13007_clean_{n}.json")
    if p == "variants":
        O = {}
        for (sd, v, *_), B in P.imap_unordered(job, [(0, v, s, 60, 40) for v in range(8) for s in range(4)]): O.setdefault(str(V[v]), []).extend(B)
        for k in O: O[k] = sorted(O[k])[:60]; print(k, "chi2", round(O[k][0][0], 2), O[k][0][1:])
        json.dump(O, open(dst("variants"), "w"))
    if p == "control":
        n = int(sys.argv[2]); O = {}
        for (sd, v, *_), B in P.imap_unordered(job, [(sd, v, 0, 40, 1) for sd in range(1, n + 1) for v in range(8)], chunksize=4): O.setdefault(sd, {})[v] = B[0][0]
        a = np.array([[O[s][v] for v in range(8)] for s in sorted(O)]); json.dump(a.tolist(), open(dst("control"), "w")); print("n", n, "best variant (u, heavy heavy): below 1.5, 5, 10:", [(a[:, 0] < c).sum() for c in (1.5, 5, 10)], "any of 8 variants:", [(a.min(1) < c).sum() for c in (1.5, 5, 10)]); print("smallest", np.sort(a[:, 0])[:5], np.sort(a.min(1))[:5])
