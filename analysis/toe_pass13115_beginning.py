"""Pass 13115: a timeless state contains at most one beginning.

Psi with (H_C+H_R)Psi=0 fixes only the weights w_i=|<E_i|psi>|^2.  A 'beginning' is a history state that is a
product over all N parts (no part carries a record of another).  Theorem (see PASS13115_ROUND.md): for almost every
eigenbasis no two different product states share all weights, if  2*sum_k 2(d_k-1) < D-1  (qubits: 4N < 2^N-1, N>=5).
Test 1: search all product states for equal weights, below and above the bound.
Test 2: search all clocks (all phases) for a product state, starting from random phases.
"""
import json, sys, numpy as np
from multiprocessing import Pool
from scipy.optimize import least_squares, minimize
SIG = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def op(N, d):
    m = np.eye(1, dtype=complex)
    for k in range(N): m = np.kron(m, d.get(k, np.eye(2)))
    return m


def basis(N, kind, rng):
    D = 2**N
    if kind == "haar": q, r = np.linalg.qr(rng.normal(size=(D, D)) + 1j * rng.normal(size=(D, D))); return q * (np.diag(r) / abs(np.diag(r)))
    H = sum(rng.normal() * op(N, {k: SIG[a]}) for k in range(N) for a in range(3))
    H = H + sum(rng.normal() * op(N, {k: SIG[a], k + 1: SIG[b]}) for k in range(N - 1) for a in range(3) for b in range(3))
    return np.linalg.eigh(H)[1]


def product(x):
    """angles (N,2) -> state, and derivatives with respect to every angle"""
    q = [(np.array([np.cos(a), np.sin(a) * np.exp(1j * b)]), np.array([-np.sin(a), np.cos(a) * np.exp(1j * b)]), np.array([0, 1j * np.sin(a) * np.exp(1j * b)])) for a, b in x.reshape(-1, 2)]
    def kr(l):
        m = np.ones(1, complex)
        for v in l: m = np.kron(m, v)
        return m
    f = [t[0] for t in q]
    return kr(f), np.array([kr(f[:k] + [q[k][j]] + f[k + 1:]) for k in range(len(q)) for j in (1, 2)]).T


def twins(job):
    N, kind, seed, starts = job; rng = np.random.default_rng([N, seed, kind == "haar"]); U = basis(N, kind, rng).conj().T
    x0 = rng.uniform(0, np.pi, 2 * N); p, _ = product(x0); w = abs(U @ p)**2; s = 2**(N / 2)
    def fun(x): return s * (abs(U @ product(x)[0])**2 - w)
    def jac(x): v, d = product(x); return s * 2 * ((U @ v).conj()[:, None] * (U @ d)).real
    found = []; hit = 0; best = 9.0
    for _ in range(starts):
        r = least_squares(fun, rng.uniform(0, np.pi, 2 * N) * np.tile([1, 2], N), jac=jac, method="trf", max_nfev=200, xtol=1e-14, ftol=1e-14, gtol=1e-14)
        v = product(r.x)[0]
        if r.cost < 1e-20:
            hit += 1
            if all(abs(np.vdot(v, u)) < 1 - 1e-6 for u in found): found.append(v)
        else: best = min(best, r.cost)
    other = [v for v in found if abs(np.vdot(v, p)) < 1 - 1e-6]
    J = jac(x0); sv = np.linalg.svd(J, compute_uv=False)
    return dict(N=N, basis=kind, seed=seed, starts=starts, exact_hits=hit, other_beginnings=len(other), smallest_singular_value=float(sv[-1]) if len(sv) == 2 * N and 2**N >= 2 * N else 0.0, next_best_cost=float(best))


def clocks(job):
    N, kind, seed, starts = job; rng = np.random.default_rng([7, N, seed, kind == "haar"]); U = basis(N, kind, rng); D = 2**N
    p, _ = product(rng.uniform(0, np.pi, 2 * N)); a0 = abs(U.conj().T @ p)
    if kind == "generic state": pass
    def f(phi):
        a = a0 * np.exp(1j * phi); v = U @ a; F = N; g = np.zeros(D, complex)
        for k in range(N):
            t = np.moveaxis(v.reshape([2] * N), k, 0).reshape(2, -1); r = t @ t.conj().T; F -= np.trace(r @ r).real
            g += np.moveaxis((r @ t).reshape([2] * N), 0, k).ravel()
        return F, 4 * (np.conj(U.conj().T @ g) * 1j * a).real * -1
    ok = 0; vals = []; same = 0
    for _ in range(starts):
        r = minimize(f, rng.uniform(0, 2 * np.pi, D), jac=True, method="L-BFGS-B", options=dict(maxiter=3000, maxfun=4000, ftol=1e-15, gtol=1e-10))
        vals.append(r.fun)
        if r.fun < 1e-7: ok += 1; same += abs(np.vdot(U @ (a0 * np.exp(1j * r.x)), p)) > 1 - 1e-4
    vals = np.sort(vals); rest = vals[vals > 1e-7]
    return dict(N=N, basis=kind, seed=seed, starts=starts, found_product_state=ok, of_these_the_original=int(same), next_lowest=float(rest[0]) if len(rest) else None)


if __name__ == "__main__":
    A = [(N, k, s, n) for N, n in ((2, 60), (3, 150), (4, 300), (5, 300), (6, 200)) for k in ("haar", "local") for s in range(4)]
    B = [(N, k, s, n) for N, n in ((5, 60), (6, 40), (7, 24), (8, 10)) for k in ("haar", "local") for s in range(2)]
    with Pool(9) as p: ra = p.map_async(twins, A[::-1], chunksize=1); rb = p.map_async(clocks, B[::-1], chunksize=1); ra, rb = ra.get(), rb.get()
    json.dump(dict(bound="4N < 2^N - 1", twins=ra[::-1], clocks=rb[::-1]), open("data/toe_pass13115_beginning.json", "w"), indent=1)
    for r in ra[::-1] + rb[::-1]: print(*r.values())
