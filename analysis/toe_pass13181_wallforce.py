"""Pass 13181 D: walls with the forces switched on.  A flat wall in three dimensions depends on one direction only; only the links crossing it matter and magnetic energy vanishes.  Link = exp(t), t in E6 (78 numbers), price M2 |part of t outside SU(3)^3|^2 (E6 broken there), field law of 13180 with price m2 on coloured numbers.
 open chain of n points, ends pinned to the left and the mirror state up to a turn of the unbroken group (ends: pinned exactly; links do the turning)."""
import json
import numpy as np
from scipy.linalg import expm, expm_frechet
from scipy.optimize import minimize
from concurrent.futures import ProcessPoolExecutor
import toe_pass13180_law as L
import toe_pass13180_walls as Wl
def basis():
    Y = L.compact(L.algebra()); T = L.tri(Y); nr = lambda Z: np.linalg.qr(np.concatenate([Z.real.reshape(len(Z), -1), Z.imag.reshape(len(Z), -1)], 1).T)[0].T; t = nr(T); y = nr(Y); q = y - y @ t.T @ t; u, s, v = np.linalg.svd(q, full_matrices=False); c = v[s > 1e-6]; f = lambda b: (b[:, :729] + 1j * b[:, 729:]).reshape(-1, 27, 27); return f(t) * 3 ** .5, f(c) * 3 ** .5
IN, OUT = basis(); ALL = np.concatenate([IN, OUT]); K = .5
def swap_turn():                                                          # an E6 element that fixes the first height and turns (21) into (12): zero wall
    A, B = L.e[L.ix(2, 2)], [L.e[L.ix(2, 1)], L.e[L.ix(1, 2)]]; r = np.random.default_rng(0)
    def f(t): U = expm(np.einsum("a,aij->ij", t, ALL)); return 2 - abs(np.vdot(A, U @ A)) ** 2 - abs(np.vdot(B[1], U @ B[0])) ** 2
    def j(t): X = np.einsum("a,aij->ij", t, ALL); U = expm(X); p, q = np.vdot(A, U @ A), np.vdot(B[1], U @ B[0]); G = np.conj(p) * np.outer(A, A) + np.conj(q) * np.outer(B[1], B[0]); R = expm_frechet(X.conj().T, G.conj(), compute_expm=False); return f(t), -2 * np.einsum("aij,ij->a", ALL.conj(), R).real
    return min((minimize(j, r.normal(size=78) * .3, jac=True, method="L-BFGS-B", options=dict(maxiter=500)) for _ in range(3)), key=lambda o: o.fun)
def wall(a):
    m2, M2, links, n, seed = a; G = {"none": ALL[:0], "SU3^3": IN, "E6": ALL}[links]; g = len(G); pr = np.concatenate([np.zeros(min(g, 24)), np.full(max(g - 24, 0), M2)]); r = np.random.default_rng(seed); A, B = Wl.state(L.e[8], L.e[7]), Wl.state(L.e[8], L.e[5]); N = n - 2
    def split(z): x = (z[:81 * N] + 1j * z[81 * N:162 * N]).reshape(N, 27, 3); return x, z[162 * N:].reshape(n - 1, g)
    def f(z):
        y, t = split(z); nr = np.sqrt((abs(y) ** 2).sum((1, 2), keepdims=True)); x = y / nr; X = np.concatenate([A[None], x, B[None]]); e = sum(p.sum() for p in Wl.parts(X, Wl.C, Wl.ETA, Wl.DE, m2)) - .875 * n; gx = Wl.grad(X, Wl.C, Wl.ETA, Wl.DE, m2); gt = np.zeros_like(t)
        for k in range(n - 1):
            if g: M = np.einsum("a,aij->ij", t[k], G); U = expm(M)
            V = U @ X[k + 1] if g else X[k + 1]; D = X[k] - V; e += K * (abs(D) ** 2).sum(); gx[k] += 2 * K * D; gx[k + 1] -= 2 * K * (U.conj().T @ D if g else D)
            if g: R = expm_frechet(M.conj().T, D @ X[k + 1].conj().T, compute_expm=False); gt[k] = -2 * K * np.einsum("aij,ij->a", G.conj(), R).real + 2 * pr * t[k]; e += (pr * t[k] ** 2).sum()
        h = gx[1:-1]; h = (h - x * np.einsum("nij,nij->n", x.conj(), h).real[:, None, None]) / nr; return e, np.concatenate([h.real.ravel(), h.imag.ravel(), gt.ravel()])
    x0 = np.array([A if k < N // 2 else B for k in range(N)]) + .05 * (r.normal(size=(N, 27, 3)) + 1j * r.normal(size=(N, 27, 3))); z = np.concatenate([x0.real.ravel(), x0.imag.ravel(), .05 * r.normal(size=(n - 1) * g)])
    o = minimize(f, z, jac=True, method="L-BFGS-B", options=dict(maxiter=1500, maxfun=1600)); return dict(m2=m2, M2=M2, links=links, n=n, seed=seed, wall=float(o.fun), steps=int(o.nit))
if __name__ == "__main__":
    s = swap_turn(); o = dict(swap_element_misfit=float(s.fun)); print(o, flush=True)
    J = [(.3, 0., "none", 10, 0), (.3, 0., "SU3^3", 10, 0), (.3, 0., "SU3^3", 10, 1)] + [(.3, M, "E6", 10, k) for M in (0., .01, .1, 1.) for k in (0, 1)]
    with ProcessPoolExecutor(4) as ex: o["walls"] = list(ex.map(wall, J))
    [print(w) for w in o["walls"]]; json.dump(o, open("../data/toe_pass13181_wallforce.json", "w"), indent=1)
