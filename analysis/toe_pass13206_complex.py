"""Pass 13206 B: members with complex numbers.  CP violation = J = Im( V_us V_cb V_ub* V_cs* ).
 one(u, g): strengths 10^u, dice g (400 real parts, 400 imaginary parts).  with zero imaginary parts it must give the numbers of toe_pass13205_evolve.one."""
import sys, json, itertools
import numpy as np
import scipy.linalg as sl
import scipy.sparse as sp
import toe_pass13206_csize as Z
from toe_pass13204_charm import FIX, OPT
Z.null.__defaults__ = (1e-12,); NULL = Z.null; OM = {}; ALL = dict(ct=.003, sb=.018, mutau=.059, etau=2.8e-4, Vcb=.04, Vub=.0035, Vus=.225, btau=.8, Vtd=.0086); JM = 3e-5
def steady(A, *k):
    B = NULL(A, *k); n = B.shape
    if 0 in n: return B
    if n not in OM: OM[n] = np.random.RandomState(n[0] * 1000 + n[1]).normal(size=n)
    U, _, V = np.linalg.svd(OM[n] @ B.conj().T); return U @ V @ B
class Dice:
    def __init__(s, g): s.g, s.i = g, 0
    def normal(s, size=None):
        n = 1 if size is None else int(np.prod(size)); v = s.g[s.i:s.i + n]; s.i += n
        if len(v) < n: v = np.concatenate([v, np.random.default_rng(1).normal(size=n - len(v))])
        return v[0] if size is None else v.reshape(size)
def member(u, g):
    c = g[:400] + 1j * g[400:]; Z.null = steady
    try: return Z.M({m: c[i] * 10 ** a for i, (m, a) in enumerate(zip(FIX + OPT, u))}, Dice(c[7:]))
    finally: Z.null = NULL
def top(s, c):
    pr = list(itertools.combinations(range(7), 2)); tr = list(itertools.combinations(range(7), 3)); G = [((i, j), 6 + s.db[i] + s.db[j], s.sb[i] + s.sb[j] + 3 * s.ga) for i, j in pr] + [("a4", 7, 4 * s.ga)]; ix = s.sp(G, c); n_ = lambda f: Z.plus((-1, f))
    D = {(i, j, k): [((j, k), s.f[i]), ((i, k), n_(s.f[j])), ((i, j), s.f[k])] for i, j, k in tr}; D.update({("a", j): [((min(i, j), max(i, j)), s.g[i] if i < j else n_(s.g[i])) for i in range(7) if i != j] + [("a4", n_(s.f[j]))] for j in range(7)})
    R = np.array(s.rel(G, c, ix, [(t, 4 + sum(s.db[i] for i in t), sum(s.sb[i] for i in t) + 2 * s.ga) for t in tr] + [(("a", j), 5 + s.db[j], s.sb[j] + 3 * s.ga) for j in range(7)], D)); R /= np.linalg.norm(R, axis=1)[:, None]; R = sp.csr_matrix(R)
    A = (R.conj().T @ R).toarray(); A[np.diag_indices(len(A))] += 1e-12 * np.trace(A).real / len(A); L = sl.cho_factor(A, overwrite_a=True, check_finite=False); x = np.random.default_rng(1).normal(size=len(ix)) + 0j
    for k in range(12):
        x = sl.cho_solve(L, x, check_finite=False); x /= np.linalg.norm(x); q = float(abs(R @ x).max())
        if k > 2 and q < 1e-12: break
    return ix, x, q
def heavy(s, c):
    G = s.BC; ix = s.sp(G, c); i2 = s.sp([("cc", 4, 2 * s.ga)], c); w = np.array([Z.nr(m) for _, m in ix]); w2 = np.array([Z.nr(m) for _, m in i2]); I = np.array(s.rel([("cc", 4, 2 * s.ga)], c, i2, [], {})) * w2; A = np.zeros((len(ix), len(i2)), complex)
    for (j, m), i in ix.items():
        for k, a in s.f[j].items(): A[i, i2["cc", Z.add(k, m)]] += a
    A = A * w2 / w[:, None]; B = Z.rowspace(I); A = A - A @ B.conj().T @ B; x = np.linalg.svd(A, compute_uv=False); return float(x[{0: 37, 1: 38, 2: 38}[c] - 1] / x[0])
def tables(s):
    t = {c: s.tens(c) for c in range(3)}; U = np.array([[sum(a * b * s.F.get(Z.add(m, n), 0) for (_, m), a in zip(t[2][0], x) for (_, n), b in zip(t[1][0], y)) for y in t[1][1]] for x in t[2][1]]); b0, b1 = s.bars(0), s.bars(1); ix, lam, res = top(s, 0); Qd = Z.table(s, t[2], b1, b0, ix, lam); eL = Z.table(s, t[0], b0, b0, ix, lam); V = np.linalg.svd(Qd.reshape(-1, Qd.shape[2]))[2].conj(); return dict(U=U, D=Qd @ V[0], E=np.einsum("eab,a,mb->em", eL, V[0], V[1:]), bars=[len(b0[1]), len(b1[1])], res=res, b0=b0, V=V)
def numbers(U, D, E):
    a, u, _ = np.linalg.svd(U); b, d, _ = np.linalg.svd(D); e = np.linalg.svd(E, compute_uv=False); K = a.conj().T @ b; A = np.abs(K); J = float((K[2, 1] * K[1, 0] * K[2, 0].conj() * K[1, 1].conj()).imag)
    return dict(ct=u[1] / u[0], ut=u[2] / u[0], sb=d[1] / d[0], db=d[2] / d[0], mutau=e[1] / e[0], etau=e[2] / e[0], btau=d[0] / e[0], Vtb=A[0, 0], Vcb=A[1, 0], Vub=A[2, 0], Vus=A[2, 1], Vtd=A[0, 2], J=J, sind=abs(J) / max(A[2, 1] * A[1, 0] * A[2, 0] * A[1, 1], 1e-30))
def one(u, g):
    s = member(u, g); T = tables(s); o = {k: float(v) for k, v in numbers(T["U"], T["D"], T["E"]).items()}; o.update(bars=T["bars"], res=T["res"], colour=heavy(s, 1)); return o
def fac(x): r = [abs(np.log10(x[k] / ALL[k])) for k in ALL] + [abs(np.log10(max(abs(x["J"]), 1e-12) / JM))]; return np.array(r)
def cost(x): r = fac(x); return float(np.sqrt(np.mean(r ** 2)) + .5 * max(0., np.log10(1e-3 / max(x["colour"], 1e-16))) + .1 * r.max())
if __name__ == "__main__":
    import time
    b = json.load(open("../data/toe_pass13205_evolve.json"))[0]; g = np.concatenate([b["dice"], np.zeros(400)]); u = np.array(b["power"]); t0 = time.time(); x = one(u, g); print(round(time.time() - t0, 1), "s", {k: "%.4g %.4g" % (x[k], b[k]) for k in ALL}, "J %.1e" % x["J"], x["bars"], "colour %.3g %.3g" % (x["colour"], b["colour"]))
    r = np.random.default_rng(3)
    for h in (.02, .1, .4): g[400:] = h * r.normal(size=400); x = one(u, g); print(h, {k: "%.2g" % x[k] for k in list(ALL) + ["J", "sind"]}, flush=True)
    g[400:] = 0; g2 = g.copy(); th = np.exp(1j * r.uniform(0, 6.28, 1)); c = g[:400] * th; g2[:400], g2[400:] = c.real, c.imag; x = one(u, g2); print("common phase", {k: "%.4g" % x[k] for k in ALL}, "J %.1e" % x["J"])
