"""Pass 13095: standard embedding on the Tian-Yau manifold with the swap x <-> y as left-right parity.
Exact 27^3 couplings from the Jacobian ring of W = z1 p1 + z2 p2 + z3 p3 (mod P).  Controls: dimensions 23 = 9 + 7 + 7 and 1."""
import json, itertools, os, sys
import numpy as np
P = 997; w = next(pow(g, (P - 1) // 3, P) for g in range(2, 50) if pow(g, (P - 1) // 3, P) != 1); rng = np.random.default_rng(1)
CH = [0, 0, 1, 2, 0, 0, 2, 1, 0, 0, 0]; SW = [4, 5, 6, 7, 0, 1, 2, 3, 9, 8, 10]     # variables x0-3, y0-3, z1-3
def comps(n, k): return [()] if k == 0 and n == 0 else [] if k == 0 else [(i,) + r for i in range(n + 1) for r in comps(n - i, k - 1)]
def monos(zd, ex=0, ey=0):
    return [x + y + z for z in comps(zd, 3) for x in comps(3 * z[0] + z[2] + ex, 4) for y in comps(3 * z[1] + z[2] + ey, 4)]
char = lambda m: sum(a * b for a, b in zip(m, CH)) % 3
swap = lambda m: tuple(m[SW[i]] for i in range(11))
add = lambda a, b: tuple(i + j for i, j in zip(a, b))
def poly(c):   # swap-symmetric, Z3-invariant defining equations
    W = {}
    def put(m, v): W[m] = (W.get(m, 0) + v) % P
    for x in comps(3, 4):
        m = x + (0,) * 4 + (1, 0, 0)
        if char(m) == 0: v = c[tuple(x)]; put(m, v); put(swap(m), v)
    for (i, j), v in {(0, 0): 1, (1, 1): 2, (2, 2): 3, (3, 3): 5}.items():
        e = [0] * 11; e[i] += 1; e[4 + j] += 1; e[10] = 1; put(tuple(e), v)
    return W
def d(W, i):
    o = {}
    for m, v in W.items():
        if m[i]: n = list(m); n[i] -= 1; o[tuple(n)] = v * m[i] % P
    return o
def rref(A):
    A = A.copy() % P; r = 0; piv = []
    for c in range(A.shape[1]):
        k = np.flatnonzero(A[r:, c]) if r < len(A) else []
        if len(k) == 0: continue
        k = r + k[0]; A[[r, k]] = A[[k, r]]; A[r] = A[r] * pow(int(A[r, c]), P - 2, P) % P
        q = np.flatnonzero(A[:, c]); q = q[q != r]; A[q] = (A[q] - np.outer(A[q, c], A[r])) % P; piv.append(c); r += 1
    return A[:r], piv
def functional(A):   # one-dimensional kernel of A by forward elimination and back substitution
    A = (A % P).astype(np.int32); n = A.shape[1]; r = 0; piv = []
    for c in range(n):
        k = np.flatnonzero(A[r:, c])
        if len(k) == 0: continue
        k = r + k[0]
        if k != r: A[[r, k]] = A[[k, r]]
        A[r, c:] = A[r, c:] * pow(int(A[r, c]), P - 2, P) % P; q = r + 1 + np.flatnonzero(A[r + 1:, c])
        if len(q): A[q, c:] = (A[q, c:] - A[q, c][:, None] * A[r, c:]) % P
        piv.append(c); r += 1
    free = sorted(set(range(n)) - set(piv)); phi = np.zeros(n, np.int64); phi[free[0]] = 1
    for i in range(len(piv) - 1, -1, -1): c = piv[i]; phi[c] = -int(A[i, c + 1:].astype(np.int64) @ phi[c + 1:]) % P
    return phi, len(free)
rank = lambda A: len(rref(np.asarray(A, dtype=np.int64))[1])
def ideal(W, zd, ch):
    B = [m for m in monos(zd) if char(m) == ch]; ix = {m: i for i, m in enumerate(B)}; rows = []
    for i in range(11):
        D = d(W, i); ex, ey, dz = (1, 0, 1) if i < 4 else (0, 1, 1) if i < 8 else [(-3, 0, 0), (0, -3, 0), (-1, -1, 0)][i - 8]
        if i < 8: L = monos(zd - 1, ex, ey)
        else: L = _shift(zd, i)
        for m in L:
            if (char(m) + char(next(iter(D)))) % 3 == ch: rows.append([(ix[add(m, n)], v) for n, v in D.items()])
    return B, rows
def _shift(zd, i):   # multipliers of p_i: z-degree zd, charge of z_i
    ex, ey = [(-3, 0), (0, -3), (-1, -1)][i - 8]
    return [x + y + z for z in comps(zd, 3) if 3 * z[0] + z[2] + ex >= 0 and 3 * z[1] + z[2] + ey >= 0 for x in comps(3 * z[0] + z[2] + ex, 4) for y in comps(3 * z[1] + z[2] + ey, 4)]
def dense(B, rows, extra=30):   # random combinations span the row space with failure probability ~ 1/P
    if len(rows) <= len(B) + extra: A = np.zeros((len(rows), len(B)), np.int64); [A.__setitem__((r, c), v) for r, R in enumerate(rows) for c, v in R]; return A
    A = np.zeros((len(B) + extra, len(B)), np.int64)
    for R in rows:
        k = rng.integers(0, len(A), 6)
        for q in set(k.tolist()):
            s = int(rng.integers(1, P))
            for c, v in R: A[q, c] = (A[q, c] + s * v) % P
    return A
def run(seed):
    g = np.random.default_rng(seed); W = poly({tuple(x): int(g.integers(1, P)) for x in comps(3, 4)}); basis = {}
    for ch in range(3):
        B, R = ideal(W, 1, ch); A, piv = rref(dense(B, R)); basis[ch] = [B[i] for i in range(len(B)) if i not in piv]
    B, R = ideal(W, 3, 0); phi, nfree = functional(dense(B, R))
    dims = [len(basis[c]) for c in range(3)] + [nfree]
    assert dims == [9, 7, 7, 1], dims
    assert all(sum(v * int(phi[c]) for c, v in row) % P == 0 for row in R)   # kills every generator, not only the random combinations
    ix = {m: i for i, m in enumerate(B)}; f = lambda *m: int(phi[ix[add(add(m[0], m[1]), m[2])]])
    sgn = {f(swap(b), (0,) * 11, (0,) * 11) * pow(f(b, (0,) * 11, (0,) * 11), P - 2, P) % P for b in B if f(b, (0,) * 11, (0,) * 11)}
    assert len(sgn) == 1 and sgn <= {1, P - 1}; s = 1 if sgn == {1} else -1           # swap acts on fields as s * swap, so that the coupling is invariant
    L, Q = basis[0], basis[1]; Qc = [swap(q) for q in Q]
    combos = {e: [] for e in (1, -1)}   # even and odd lambda: l + e s swap(l)
    M9 = lambda l, e: np.array([[(f(l, a, b) + e * s * f(swap(l), a, b)) % P for b in L] for a in L])
    M7 = lambda l, e: np.array([[(f(l, a, b) + e * s * f(swap(l), a, b)) * s % P for b in Qc] for a in Q])
    # H fields in a parity basis: even first
    pr = {e: _indep([[(int(a == b), e * s, swap(a)) for b in L] for a in L], L, e * s, phi, f) for e in (1, -1)}
    out = dict(seed=seed, dims=dims, sign=s, n_even=len(pr[1]), n_odd=len(pr[-1]))
    r = lambda n: g.integers(0, P, n)
    def lam(e): c = r(len(pr[e])); return [(int(x), l) for x, l in zip(c, pr[e])], e
    def D(v): c, e = v; return sum(x * M7(l, e) for x, l in c) % P
    def H(v, ea, eb):
        c, e = v; F = lambda a, b: sum(x * (f(l, a, b) + e * s * f(swap(l), a, b)) for x, l in c)
        return np.array([[(F(a, b) + ea * s * F(swap(a), b) + eb * s * F(a, swap(b)) + ea * eb * F(swap(a), swap(b))) % P for b in pr[eb]] for a in pr[ea]])
    e, o = lam(1), lam(-1); De, Do = D(e), D(o)
    out.update(D_even_symmetric=bool(((De - De.T) % P == 0).all()), D_odd_antisymmetric=bool(((Do + Do.T) % P == 0).all()), rank_D_even=rank(De), rank_D_odd=rank(Do), rank_D_both=rank(De + Do),
      H_even=[rank(H(e, 1, 1)), rank(H(e, -1, -1)), int((H(e, 1, -1) % P).any())], H_odd=[int((H(o, 1, 1) % P).any()), int((H(o, -1, -1) % P).any()), rank(H(o, 1, -1))])
    allo = [M7(l, -1).ravel() for l in pr[-1]]; alle = [M7(l, 1).ravel() for l in pr[1]]; out.update(span_D_even=rank(alle), span_D_odd=rank(allo) if allo else 0)
    return out
def _indep(_, L, es, phi, f):   # independent representatives l such that l + es swap(l) are independent in the ring (tested against the pairing by couplings)
    rows, keep, T = [], [], [(a, b) for a in L for b in L]
    for l in L:
        v = [(f(l, a, b) + es * f(swap(l), a, b)) % P for a, b in T]
        if rank(rows + [v]) > len(rows): rows.append(v); keep.append(l)
    return keep
if __name__ == "__main__":
    O = [run(int(sys.argv[1]))] if len(sys.argv) > 1 else [run(s) for s in (1, 2)]
    for o in O: print(o)
    json.dump(O, open(os.path.join(os.path.dirname(__file__), "..", "data", "toe_pass13095_swap_%s.json" % (sys.argv[1] if len(sys.argv) > 1 else "all")), "w"), indent=1)
