"""Pass 13116d: two different universes with the same list?

Family: Ising chain, H = sum J_i Z_i Z_{i+1} + x_i X_i + z_i Z_i (all couplings free), product beginning.
Data: energies and weights.  Fit from RANDOM starts, collect every exact fit, compare quantities that do not
change under the known relabelings (sign flips by local X, Y, Z; reading the chain from the other end; mirror).
Second question: do the energies alone (no weights) already fix the law?
"""
import json, sys, time, numpy as np
from multiprocessing import Pool
from numba import njit
from toe_pass13115_beginning import SIG, op, product


def gens(N): return np.array([op(N, {k: SIG[2], k + 1: SIG[2]}) for k in range(N - 1)] + [op(N, {k: SIG[0]}) for k in range(N)] + [op(N, {k: SIG[2]}) for k in range(N)]).real


def lists(v, G, N, state, jac=False):
    m = len(G); H = np.tensordot(v[:m], G, 1); E, U = np.linalg.eigh(H); s = 2**(N / 2)
    if not jac and not state: return E
    M = np.einsum("ai,gab,bj->gij", U, G, U, optimize=True); dE = np.einsum("gii->ig", M)
    if not state: return dE
    p, dp = product(v[m:]); a = U.T @ p
    if not jac: return np.concatenate([E, s * abs(a)**2])
    d = E[:, None] - E[None]; np.fill_diagonal(d, np.inf); d = np.where(abs(d) < 1e-9, 1e-9, d)
    dw = 2 * s * (a.conj()[:, None] * np.concatenate([np.einsum("gij,ij,j->ig", M, 1 / d, a, optimize=True), U.T @ dp], 1)).real
    return np.vstack([np.hstack([dE, np.zeros((len(E), 2 * N))]), dw])


def invariants(v, N, state):
    J, x, z = v[:N - 1], v[N - 1:2 * N - 1], v[2 * N - 1:3 * N - 1]; o = []
    for r in (1, -1):
        q = [abs(J[::r]), abs(x[::r]), abs(z[::r]), z[::r][:-1] * J[::r] * z[::r][1:]]
        if state:
            a, b = v[3 * N - 1:].reshape(N, 2).T; B = np.array([np.sin(2 * a) * np.cos(b), np.sin(2 * a) * np.sin(b), np.cos(2 * a)])[:, ::r]; q += [x[::r] * B[0], z[::r] * B[2], abs(B[1])]
        o.append(np.concatenate(q))
    return o


@njit(cache=True)
def full(v, G, N, state):
    m = len(G); D = 2**N; H = np.zeros((D, D))
    for g in range(m): H += v[g] * G[g]
    E, U = np.linalg.eigh(H); n = len(v); f = np.zeros(2 * D if state else D); J = np.zeros((len(f), n)); f[:D] = E; M = np.zeros((m, D, D))
    for g in range(m):
        M[g] = U.T @ G[g] @ U
        for i in range(D): J[i, g] = M[g, i, i]
    if not state: return f, J
    q = np.zeros((2 * N + 1, D), np.complex128)          # the product state, then its derivatives
    for c in range(2 * N + 1):
        for i in range(D):
            z = 1. + 0j
            for k in range(N):
                a, b = v[m + 2 * k], v[m + 2 * k + 1]; bit = (i >> (N - 1 - k)) & 1; e = np.exp(1j * b)
                if c == 2 * k + 1: z *= np.cos(a) * e if bit else -np.sin(a)
                elif c == 2 * k + 2: z *= 1j * np.sin(a) * e if bit else 0.
                else: z *= np.sin(a) * e if bit else np.cos(a)
            q[c, i] = z
    A = q @ U.astype(np.complex128); s = 2**(N / 2)
    for i in range(D):
        f[D + i] = s * abs(A[0, i])**2
        for c in range(2 * N): J[D + i, m + c] = 2 * s * (np.conj(A[0, i]) * A[c + 1, i]).real
        for g in range(m):
            z = 0j
            for j in range(D):
                if j != i:
                    d = E[i] - E[j]; z += M[g, i, j] / (d if abs(d) > 1e-9 else 1e-9) * A[0, j]
            J[D + i, g] = 2 * s * (np.conj(A[0, i]) * z).real
    return f, J


@njit(cache=True)
def lm(v, y, G, N, state, iters):
    lam = 1e-2; f, J = full(v, G, N, state); r = f - y; c = (r * r).sum(); slow = 0
    for _ in range(iters):
        A = J.T @ J; g = J.T @ r
        for i in range(len(v)): A[i, i] += lam * (A[i, i] + 1e-9)
        w = v - np.linalg.solve(A, g); f2, J2 = full(w, G, N, state); r2 = f2 - y; c2 = (r2 * r2).sum()
        if c2 < c:
            slow = slow + 1 if c2 > c * (1 - 1e-5) else 0
            v, J, r, c = w, J2, r2, c2; lam = max(lam / 4, 1e-13)
        else: lam *= 3; slow += 1
        if c < 1e-24 or slow > 25 or lam > 1e12: break
    return v, c


def search(job):
    N, seed, state, limit = job; rng = np.random.default_rng([N, seed]); G = gens(N); m = len(G); new = lambda r: np.concatenate([r.normal(size=m), r.uniform(0, 1.5, 2 * N) if state else []])
    x0 = new(rng); y, J = full(x0, G, N, state); sv = np.linalg.svd(J, compute_uv=False); r2 = np.random.default_rng([5, seed]); n = ex = same = 0; bad = 9.; ref = invariants(x0, N, state)[0]; others = []; t0 = time.time()
    while time.time() - t0 < limit:
        v, c2 = lm(new(r2), y, G, N, state, 300); n += 1
        if c2 < 1e-20:
            c = invariants(v, N, state); ex += 1
            if min(abs(q - ref).max() for q in c) < 1e-5: same += 1
            else:
                for o in others:
                    if min(abs(q - np.array(o["inv"])).max() for q in c) < 1e-5: o["hits"] += 1; break
                else: others.append(dict(inv=c[0].tolist(), v=v.tolist(), hits=1))
        else: bad = min(bad, c2)
    return dict(N=N, seed=seed, with_weights=state, unknowns=len(x0), data=(2 if state else 1) * (2**N - 1), rank=int((sv > 1e-9 * sv[0]).sum()), tries=n, exact=ex, exact_and_same_universe=same, other_universes=len(others), others=others[:4], best_failed=float(bad))


if __name__ == "__main__":
    rng = np.random.default_rng(0)                       # the compiled lists against the plain ones
    for st in (True, False):
        v = rng.normal(size=19 if st else 11); f, J = full(v, gens(4), 4, st); assert abs(f - lists(v, gens(4), 4, st)).max() < 1e-9 and abs(J - lists(v, gens(4), 4, st, True)).max() < 1e-6
    L = [(3, s, st, 15) for s in range(8) for st in (True, False)] + [(4, s, st, 25) for s in range(8) for st in (True, False)] + [(5, s, True, 25) for s in range(3)]
    with Pool(5) as p: R = p.map(search, L, chunksize=1)
    json.dump(R, open("data/toe_pass13116_second.json", "w"), indent=1); [print(*[len(v) if isinstance(v, list) else v for v in q.values()]) for q in R]
