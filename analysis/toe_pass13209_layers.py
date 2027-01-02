"""Pass 13209 N (no strings): masses from copying with noise.   a family pattern is a vector with three entries.  it is handed on N times; every hand-over is a random 3 x 3 complex table (all entries equally likely in size, no preferred direction).
 tens pass N10 layers (A = product of N10 random tables), fives pass N5 layers (B).   Y_u = A R_u A^T,  Y_d = A R_d B^T,  Y_e = B' .. same A, B with another random core,  m_nu = B R_n B^T.   R = random cores of order one.
 only two whole numbers are chosen.  14 measured numbers at high energy (ratios of masses, mixings, J; three neutrino mixings and the ratio of the two mass steps).  overall sizes are not used.
 score: with the mean and the scatter of the logarithms of the random worlds, how typical is ours?   chi2 = Mahalanobis distance, p = share of random worlds that are further out than ours (so p near .5 = typical, p near 0 = excluded).   second score: log density, which also rewards sharp predictions.
 known relatives: anarchy of neutrinos (Hall Murayama Weiner 2000), products of random tables for hierarchies (von Gersdorff 2017), Froggatt Nielsen charges."""
import sys, json
import numpy as np
OBS = dict(ut=7e-6, ct=.003, db=9e-4, sb=.018, emu=.0048, mutau=.059, Vus=.225, Vcb=.04, Vub=.0035, J=3e-5, s12=.307, s23=.56, s13=.022, r=.0295); K = list(OBS)
def g(r, n): return (r.normal(size=(n, 3, 3)) + 1j * r.normal(size=(n, 3, 3))) / 2 ** .5
def prod(r, n, N):
    A = np.broadcast_to(np.eye(3) + 0j, (n, 3, 3)).copy()
    for _ in range(N): A = g(r, n) @ A; A /= np.linalg.norm(A, axis=(1, 2))[:, None, None]
    return A
def worlds(n, N10, N5, seed=0, NL=None):
    r = np.random.default_rng(seed); A, B = prod(r, n, N10), prod(r, n, N5); t = lambda M: M.transpose(0, 2, 1); A = t(A); B = t(B); s = g(r, n); u, d, e = A @ (s + t(s)) @ t(A), A @ g(r, n) @ t(B), A @ g(r, n) @ t(B); s = g(r, n); v = B @ (s + t(s)) @ t(B)
    a, x, _ = np.linalg.svd(u); b, y, _ = np.linalg.svd(d); V = a.conj().transpose(0, 2, 1) @ b; z, l = np.linalg.svd(t(e))[:2]; c, m, _ = np.linalg.svd(v); U = z.conj().transpose(0, 2, 1) @ c; U = U[:, ::-1]; P = abs(U[:, 0]) ** 2          # row 0 = electron; neutrino columns heavy -> light
    J = abs((V[:, 2, 1] * V[:, 1, 0] * V[:, 2, 0].conj() * V[:, 1, 1].conj()).imag); q = m ** 2; s13 = P[:, 0]; s12 = P[:, 1] / (1 - s13); s23 = abs(U[:, 1, 0]) ** 2 / (1 - s13)
    return np.stack([x[:, 2] / x[:, 0], x[:, 1] / x[:, 0], y[:, 2] / y[:, 0], y[:, 1] / y[:, 0], l[:, 2] / l[:, 1], l[:, 1] / l[:, 0], abs(V[:, 2, 1]), abs(V[:, 1, 0]), abs(V[:, 2, 0]), J, s12, s23, s13, (q[:, 1] - q[:, 2]) / (q[:, 0] - q[:, 2])], 1)
def tr(x): x = np.array(x, float); y = np.log(x); i = [K.index(k) for k in ("s12", "s23", "s13", "r")]; y[..., i] = np.log(x[..., i] / (1 - x[..., i])); return y
def score(w, o=None):
    L = tr(w); o = tr([OBS[k] for k in K]) if o is None else o; m, S = L.mean(0), np.cov(L.T); I = np.linalg.inv(S); d = lambda v: np.einsum("...i,ij,...j->...", v - m, I, v - m); c = float(d(o)); return dict(chi2=c, p=float((d(L) > c).mean()), logdens=float(-.5 * c - .5 * np.linalg.slogdet(S)[1] - 7 * np.log(2 * np.pi)), pulls=dict(zip(K, np.round((o - m) / np.sqrt(np.diag(S)), 2).tolist())), median=dict(zip(K, np.median(w, 0).tolist())))
if __name__ == "__main__":
    n = 40000; R = []
    for a in range(0, 9):
        for b in range(0, 6): x = score(worlds(n, a, b, 10 * a + b)); R.append(dict(N10=a, N5=b, **x))
    R.sort(key=lambda x: -x["logdens"])
    for x in R[:6] + [x for x in R if (x["N10"], x["N5"]) == (0, 0)]: print("layers ten %d five %d  chi2 %.1f (14 numbers)  p %.3f  log density %.1f" % (x["N10"], x["N5"], x["chi2"], x["p"], x["logdens"]))
    b = R[0]; print("pulls", b["pulls"]); print("median", {k: "%.2g" % v for k, v in b["median"].items()}); w = worlds(200000, b["N10"], b["N5"], 99); q = abs(np.log(w / np.array([OBS[k] for k in K]))); q = q.max(1); print("all 14 within x3: %.5f, x5: %.5f" % ((q < np.log(3)).mean(), (q < np.log(5)).mean()))
    json.dump(R, open("../data/toe_pass13209_layers.json", "w"), indent=1)
