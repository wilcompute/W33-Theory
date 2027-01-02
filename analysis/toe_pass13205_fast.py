"""Pass 13205: a fast copy of the size programme.  the slow step (a vector killed by about 3900 relations in 4158 unknowns) is done by inverse iteration with one Cholesky factor.
 one(w, seed): the seven terms of F get strengths w (times dice);  returns mass ratios, mixings, zero checks, and the lightest heavy five per clock charge (0 doublets, 1 coloured), with both sides in the same ruler, relative to the heaviest.
 rate: size of couplings of the light triplet are not included here."""
import itertools, sys, json
import numpy as np
import scipy.linalg as sl
import scipy.sparse as sp
import toe_pass13204_size as Z
from toe_pass13204_charm import FIX, OPT
Z.null.__defaults__ = (1e-12,)      # light partners must not be counted as massless
ME = dict(ct=.003, sb=.018, mutau=.059, etau=2.8e-4, Vcb=.04, Vub=.0035, Vus=.225)
def top(s, c, r):
    pr = list(itertools.combinations(range(7), 2)); tr = list(itertools.combinations(range(7), 3)); G = [((i, j), 6 + s.db[i] + s.db[j], s.sb[i] + s.sb[j] + 3 * s.ga) for i, j in pr] + [("a4", 7, 4 * s.ga)]; ix = s.sp(G, c); n_ = lambda f: Z.plus((-1, f))
    D = {(i, j, k): [((j, k), s.f[i]), ((i, k), n_(s.f[j])), ((i, j), s.f[k])] for i, j, k in tr}; D.update({("a", j): [((min(i, j), max(i, j)), s.g[i] if i < j else n_(s.g[i])) for i in range(7) if i != j] + [("a4", n_(s.f[j]))] for j in range(7)})
    R = np.array(s.rel(G, c, ix, [(t, 4 + sum(s.db[i] for i in t), sum(s.sb[i] for i in t) + 2 * s.ga) for t in tr] + [(("a", j), 5 + s.db[j], s.sb[j] + 3 * s.ga) for j in range(7)], D)); R /= np.linalg.norm(R, axis=1)[:, None]; R = sp.csr_matrix(R)
    A = (R.T @ R).toarray(); e = 1e-12 * np.trace(A) / len(A); A[np.diag_indices(len(A))] += e; L = sl.cho_factor(A, overwrite_a=True, check_finite=False); x = r.normal(size=len(ix))
    for k in range(12):
        x = sl.cho_solve(L, x, check_finite=False); x /= np.linalg.norm(x); q = float(abs(R @ x).max())
        if k > 2 and q < 1e-12: break
    return ix, x, q
def mass(s, c, both=True):
    G = s.BC; ix = s.sp(G, c); i2 = s.sp([("cc", 4, 2 * s.ga)], c); w = np.array([Z.nr(m) for _, m in ix]); w2 = np.array([Z.nr(m) for _, m in i2]); I = np.array(s.rel([("cc", 4, 2 * s.ga)], c, i2, [], {})) * w2; A = np.zeros((len(ix), len(i2)))
    for (j, m), i in ix.items():
        for k, a in s.f[j].items(): A[i, i2["cc", Z.add(k, m)]] += a
    A = A * w2 / (w[:, None] if both else 1); B = Z.rowspace(I); A = A - A @ B.T @ B; x = np.linalg.svd(A, compute_uv=False); n = {0: 37, 1: 38, 2: 38}[c]; return float(x[n - 1] / x[0]), float(x[n] / x[0]) if len(x) > n else 0.
def member(w, seed): r = np.random.default_rng(seed); F = {m: r.normal() * a for m, a in zip(FIX + OPT, w)}; return Z.M(F, r), r
def one(w, seed, full=False):
    s, r = member(w, seed); t = {c: s.tens(c) for c in range(3)}; U = np.array([[sum(a * b * s.F.get(Z.add(m, n), 0) for (_, m), a in zip(t[2][0], x) for (_, n), b in zip(t[1][0], y)) for y in t[1][1]] for x in t[2][1]])
    b0, b1 = s.bars(0), s.bars(1); ix, lam, res = top(s, 0, r); Qd = Z.table(s, t[2], b1, b0, ix, lam); eL = Z.table(s, t[0], b0, b0, ix, lam); _, S, V = np.linalg.svd(Qd.reshape(-1, Qd.shape[2])); dn = Qd @ V[0]; lp = np.einsum("eab,a,mb->em", eL, V[0], V[1:]); a, su, _ = np.linalg.svd(U); b, sd, _ = np.linalg.svd(dn); sv = np.linalg.svd(lp, compute_uv=False); K = np.abs(a.T @ b)
    o = dict(w=[float(x) for x in w], seed=seed, bars=[len(b0[1]), len(b1[1])], ct=su[1] / su[0], sb=sd[1] / sd[0], mutau=sv[1] / sv[0], etau=sv[2] / sv[0], btau=sd[0] / sv[0], Vtb=K[0, 0], Vcb=K[1, 0], Vub=K[2, 0], Vus=K[2, 1], span=S[1] / S[0], res=res, doublet=mass(s, 0)[0], colour=mass(s, 1)[0]); o = {k: (float(v) if not isinstance(v, (list, int)) else v) for k, v in o.items()}
    return (o, dict(s=s, t=t, b0=b0, b1=b1, V=V, U=U, dn=dn, lp=lp, lam=(ix, lam))) if full else o
def miss(x, keys=ME): return float(np.sqrt(np.mean([np.log10(x[k] / ME[k]) ** 2 for k in keys])))
if __name__ == "__main__":
    import time, toe_pass13204_scan as S
    for k, sd in ((1., 1), (30., 2)):
        t0 = time.time(); x = one((1, 1, 1, k, k, k, k), sd); t1 = time.time(); y = S.one(k, sd); print(k, round(t1 - t0, 1), "s against", round(time.time() - t1, 1), {a: "%.5g %.5g" % (x[a], y[a]) for a in ME}, "span %.0e res %.0e" % (x["span"], x["res"]), x["bars"], "colour %.1e doublet %.1e" % (x["colour"], x["doublet"]), flush=True)
