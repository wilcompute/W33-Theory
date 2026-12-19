"""Pass 13006, part 5.  One tensor, one vector: H_f = mu_f + g_f S + i k_f [a]x for f = u, d, e with the SAME real symmetric S and the SAME real vector a (SO(3) families with spontaneous CP violation; Chang-Keung hep-ph/0312139).
 Quarks: 9 numbers for 10.  Charged leptons: 3 more numbers for 3 masses, so U_e is then fixed.  Usage: quarks <seeds> <inverse flags u d, e.g. 11> """
from toe_pass13005_common import *
from toe_pass13006_texture import target, LM, SM
from multiprocessing import Pool
AX = np.zeros((3, 3, 3)); AX[0, 1, 2] = AX[1, 2, 0] = AX[2, 0, 1] = 1; AX -= AX.transpose(0, 2, 1)   # [a]x
def herm(D, a): return np.diag(D).astype(complex) + 1j * np.einsum("i,ijk->jk", a, AX)
INV = [0, 0]   # 1: the shared form is the heavy partner matrix of a universal seesaw, light matrix = inverse
def eig(H, inv=0):
    w, U = np.linalg.eigh(H); w = np.where(abs(w) < 1e-25, 1e-25, w); w = 1 / w if inv else w; o = np.argsort(abs(w)); return w[o], U[:, o]
def obsq(Hu, Hd, T, ucol=None):
    v, W = T; wu, Uu = eig(Hu, INV[0]); wd, Ud = eig(Hd, INV[1]); V = Uu.conj().T @ Ud; a = abs(V) + 1e-30; c = math.sqrt(max(1 - a[0, 2]**2, 1e-12)); g = np.angle(-V[0, 0] * V[0, 2].conj() * V[1, 2] * V[1, 0].conj() * np.exp(-1j * v[3])); lu, ld = np.log(abs(wu) + 1e-30), np.log(abs(wd) + 1e-30)
    return np.r_[(np.array([lu[1] - lu[0], lu[2] - lu[1], ld[1] - ld[0], ld[2] - ld[1]]) - LM) / SM, W @ np.array([math.log(a[0, 1] / c) - v[0], math.log(a[1, 2] / c) - v[1], math.log(a[0, 2]) - v[2], g])], V
# x = D1, D2 (D3 = 1, S = shifted), a1..a3, D_d = al + D (up to scale), k
sh = lambda t: np.sign(t) * (abs(t) ** 3)   # cube: resolves small numbers of either sign
def build(x): D = np.array([sh(x[0]), sh(x[1]), 1.]); a = sh(x[2:5]); return herm(D, a), herm(D + sh(x[5]), a * sh(x[6])), D, a
def fq(x, T): return obsq(*build(x)[:2], T)[0]
def one(q):
    s, iv = q; INV[:] = iv; T = None
    from scipy.optimize import least_squares
    T = T or target(0); rng = np.random.default_rng(s); B = []
    for _ in range(60):
        x = np.cbrt(np.r_[rng.choice([-1, 1], 5) * 10 ** rng.uniform([-5, -4, -5, -5, -5], [0, 0, 0, 0, 0]), rng.choice([-1, 1], 2) * 10 ** rng.uniform([-6, -2], [.3, 2])])
        if rng.random() < .3: x[5] = np.cbrt(-x[rng.integers(0, 2)]**3 + rng.normal(0, .01))
        try: b = least_squares(fq, x, args=(T,), x_scale="jac", max_nfev=120)
        except Exception: continue
        B.append((2 * b.cost, b.x.tolist()))
    return sorted(B)[:4]
if __name__ == "__main__":
    n = int(sys.argv[1]); iv = [int(i) for i in sys.argv[2]]; INV[:] = iv
    with Pool(4) as p: R = sorted(sum(p.imap_unordered(one, [(i, iv) for i in range(n)]), []))
    T = target(0); S = []
    for c, x in R:
        if not any(abs(c - d[0]) < .05 and abs(abs(np.array(x)) - abs(np.array(d[1]))).max() < .02 for d in S): S.append((c, x))
    json.dump(S[:40], open(os.path.join(ROOT, "data", f"toe_pass13006_shared_{sys.argv[2]}.json"), "w")); np.set_printoptions(precision=5, suppress=True, linewidth=170)
    for c, x in S[:4]: print(round(c, 2), np.round(np.r_[[sh(t) for t in x]], 6), np.round(fq(np.array(x), T), 1))
