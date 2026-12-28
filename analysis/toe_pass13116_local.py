"""Pass 13116a: 'at most one beginning' for neighbour-only laws.

Claim. Let G be a graph on N qubits whose connected pieces all have >= 3 sites,
H = sum over sites and links of G of real couplings times Pauli words.  For almost
every choice of couplings and almost every product state psi, no other product state
has the same energy weights |<E_i|psi>|^2.

Exact ingredients checked here (arithmetic mod p, p = 1 mod 4, so i exists):
 (A) three-site path: the forms y^T H^k x, k = 0..7, define the fibre through one
     point (x0,y0) in (P^1)^6.  If the fibre ideal has codimension ONE in some
     multidegree, the fibre is a single reduced point (I_d cuts the Segre-Veronese
     space down to one point).  Semicontinuity then gives it generically.
 (B) attaching a site: the numbers tr(s_a H^k) have rank 3, for an end site and for
     the middle site, so the energy states' local arrows span space.
Controls that must fail: time-reversal-real H (the twin), and N = 2.
"""
import json, sys, itertools
from pathlib import Path
import numpy as np
from numba import njit, prange

I2 = np.eye(2, dtype=object)


def sqrtm1(p):
    for g in range(2, 100):
        r = pow(g, (p - 1) // 4, p)
        if r * r % p == p - 1:
            return r


def ham(N, links, rng, p, real=False):
    j = sqrtm1(p)
    S = [np.array([[0, 1], [1, 0]], dtype=object),
         np.array([[0, p - j], [j, 0]], dtype=object),
         np.array([[1, 0], [0, p - 1]], dtype=object)]

    def op(d):
        m = np.array([[1]], dtype=object)
        for k in range(N):
            m = np.kron(m, d.get(k, I2)) % p
        return m
    H = np.zeros((2**N, 2**N), dtype=object)
    for k in range(N):
        for a in range(3):
            if not (real and a == 1):
                H = (H + int(rng.integers(1, p)) * op({k: S[a]})) % p
    for k, l in links:
        for a in range(3):
            for b in range(3):
                if not (real and (a == 1) != (b == 1)):
                    H = (H + int(rng.integers(1, p)) * op({k: S[a], l: S[b]})) % p
    return H, S, op


@njit(parallel=True, cache=True)
def rank(A, p):
    A = A.copy()
    n, m = A.shape
    r = 0
    for c in range(m):
        q = -1
        for i in range(r, n):
            if A[i, c]:
                q = i
                break
        if q < 0:
            continue
        if q != r:
            for k in range(m):
                t = A[q, k]; A[q, k] = A[r, k]; A[r, k] = t
        inv, b, e = 1, A[r, c], p - 2
        while e:
            if e & 1:
                inv = inv * b % p
            b = b * b % p
            e >>= 1
        for k in range(c, m):
            A[r, k] = A[r, k] * inv % p
        for i in prange(r + 1, n):
            f = A[i, c]
            if f:
                for k in range(c, m):
                    A[i, k] = (A[i, k] - f * A[r, k]) % p
        r += 1
        if r == n:
            break
    return r


def fibre(N, H, x0, y0, deg, p):
    """dim (S/I) in multidegree deg (length 2N) for the fibre through (x0,y0)."""
    D = 2**N
    P, forms = np.eye(D, dtype=object), []
    for _ in range(D):
        forms.append(P % p)
        P = P.dot(H) % p

    def prod(v):
        m = np.array([1], dtype=object)
        for a in v:
            m = np.kron(m, a) % p
        return m
    X, Y = prod(x0), prod(y0)
    c = [int(Y.dot(F).dot(X) % p) for F in forms]
    k0 = next(k for k in range(D) if c[k])
    fs = [(c[k0] * forms[k] - c[k] * forms[k0]) % p for k in range(D) if k != k0]
    dims = [d + 1 for d in deg]
    M = int(np.prod(dims))
    strides = [int(np.prod(dims[i + 1:])) for i in range(2 * N)]
    # exponent of the form's monomial: x-bits then y-bits
    off = np.zeros((D, D), dtype=np.int64)
    for r in range(D):
        for s in range(D):
            bits = [(s >> (N - 1 - k)) & 1 for k in range(N)] + [(r >> (N - 1 - k)) & 1 for k in range(N)]
            off[r, s] = sum(b * t for b, t in zip(bits, strides))
    mult = [sum(e * t for e, t in zip(es, strides)) for es in itertools.product(*[range(d) for d in deg])]
    A = np.zeros((len(fs) * len(mult), M), dtype=np.int64)
    r = 0
    for f in fs:
        fv = f.astype(np.int64)
        for m in mult:
            A[r, off + m] = fv
            r += 1
    return M, A.shape[0], M - int(rank(A, p))


def arrows(N, H, S, op, site, p):
    rows, P = [], np.eye(2**N, dtype=object)
    for _ in range(2**N):
        rows.append([int(np.trace(op({site: s}).dot(P)) % p) for s in S])
        P = P.dot(H) % p
    return int(rank(np.array(rows, dtype=np.int64), p))


def main():
    out = {"runs": []}
    path = [(0, 1), (1, 2)]
    for p in (32749, 30029):
        assert p % 4 == 1 and all(p % q for q in range(2, int(p**.5) + 1))
        for seed in (1, 2):
            rng = np.random.default_rng(seed)
            H, S, op = ham(3, path, rng, p)
            pt = [rng.integers(1, p, 2).astype(object) for _ in range(6)]
            res = {str(d): fibre(3, H, pt[:3], pt[3:], d, p)
                   for d in [(1, 3, 4, 4, 4, 4), (1, 2, 3, 4, 5, 6)]}
            ar = [arrows(3, H, S, op, s, p) for s in range(3)]
            out["runs"].append({"p": p, "seed": seed, "fibre": res, "arrow_rank": ar})
            print(out["runs"][-1], flush=True)
    p = 32749
    rng = np.random.default_rng(5)
    H, S, op = ham(3, path, rng, p, real=True)
    pt = [rng.integers(1, p, 2).astype(object) for _ in range(6)]
    out["control_real_law"] = {str(d): fibre(3, H, pt[:3], pt[3:], d, p) for d in [(1, 3, 4, 4, 4, 4), (1, 2, 3, 4, 5, 6)]}
    H, S, op = ham(2, [(0, 1)], rng, p)
    pt = [rng.integers(1, p, 2).astype(object) for _ in range(4)]
    out["control_two_sites"] = {str(d): fibre(2, H, pt[:2], pt[2:], d, p) for d in [(3,) * 4, (5,) * 4]}
    print(out["control_real_law"], out["control_two_sites"])
    Path("data/toe_pass13116_local.json").write_text(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
