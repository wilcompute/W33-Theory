"""Pass 13192 E: two step costs.  clock of n steps, labels (1,-1,0) x step; the two heights (labels first and second) pay eps1 and eps2, one moves the clock forward, one back.  cost of an entry = cheapest way a steps of the first, b of the second.  nine numbers compared ONE BY ONE: score = largest distance in powers of ten of the median.  control: tables from random costs with the same freedom."""
import itertools, json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
r = np.random.default_rng(0); Y = [np.exp(.5 * r.normal(size=(60, 3, 3))) * np.exp(2j * np.pi * r.random((60, 3, 3))) for _ in range(2)]
OBS = np.log10([2.8e-3, 6.3e-6, 1.8e-2, 9e-4, .225, .042, .0037]); NAMES = ["c/t", "u/t", "s/b", "d/b", "Vus", "Vcb", "Vub"]
def table(q, c, n, l1, l2):
    def st(a): a = a % n; return max(min(i * l1, 99) + j * l2 for i in range(n) for j in range(n) if (a + i - j) % n == 0 and not (i and j)) if False else max((i * l1 + j * l2) for i, j in [min(((i, j) for i in range(n) for j in range(n) if (a + i - j) % n == 0), key=lambda z: -(z[0] * l1 + z[1] * l2))])
    return np.array([[st(a + b + c) for b in q] for a in q])
def nums(Eu, Ed):
    U, D = np.linalg.svd(Y[0] * 10. ** Eu), np.linalg.svd(Y[1] * 10. ** Ed); V = abs(np.einsum("nia,nib->nab", U[0].conj(), D[0])); f = lambda x: np.median(np.log10(x + 1e-30), 0); return np.r_[f(U[1][:, 1:] / U[1][:, :1]), f(D[1][:, 1:] / D[1][:, :1]), f(np.array([V[:, 2, 1], V[:, 1, 0], V[:, 2, 0]]).T)]
def job(z):
    n, k, cu, cd = z; q = (k, -k, 0); B = (99,)
    for l1, l2 in itertools.product(np.linspace(-2.2, -.3, 9), repeat=2): v = nums(table(q, cu, n, l1, l2), table(q, cd, n, l1, l2)); B = min(B, (float(abs(v - OBS).max()), n, k, cu, cd, float(l1), float(l2), v.tolist()))
    return B
def free(s):                                                              # general Froggatt-Nielsen, as a control that the seven numbers CAN be fitted: random charges 0..4 for left and right
    g = np.random.default_rng(s); B = (99,)
    for _ in range(600): a, b, c = (np.sort(g.integers(0, 5, 3)) for _ in range(3)); l = g.uniform(-1.3, -.4); v = nums(l * np.add.outer(a, b), l * np.add.outer(a, c)); B = min(B, (float(abs(v - OBS).max()), a.tolist(), b.tolist(), c.tolist(), float(l), v.tolist()))
    return B
if __name__ == "__main__":
    J = [(n, k, a, b) for n, k in ((5, 2), (7, 3), (12, 5)) for a in range(n) for b in range(n)]
    with ProcessPoolExecutor(6) as ex: O = list(ex.map(job, J, chunksize=4)); C = min(ex.map(free, range(12)))
    o = {}
    for n in (5, 7, 12): b = min(z for z in O if z[1] == n); o[str(n)] = b; print(n, "largest miss 10^%.2f" % b[0], b[2:5], "eps %.3f %.3f" % (10 ** b[5], 10 ** b[6])); [print("    %s %.2g seen %.2g" % (m, 10 ** x, 10 ** y)) for m, x, y in zip(NAMES, b[7], OBS)]
    print("free charges", "10^%.2f" % C[0], C[1:5]); json.dump(dict(best=o, free=C), open("../data/toe_pass13192_mix.json", "w"), indent=1)
