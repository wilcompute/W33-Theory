"""Pass 13109: cohomology and stability tests of the candidate W = ker(B -> C) on X = (2,2,3) in P1 x P1 x P2, C = O(2,1,1), over F_p with random maps.
H^0 of a line bundle with H^1(L - N) = 0 is polynomials modulo the equation of X; destabilising line bundles O(-N) in W are sections of W(N), i.e. kernels of polynomial matrices."""
import itertools as it, json, os
import numpy as np
from toe_pass13109_monads import h_amb, NX, T, HERE
B = [(0, 0, 1), (0, 1, -1), (1, -1, 1), (1, 0, 1), (2, -1, -1)]; C = (2, 1, 1); p = 32003; R = np.random.default_rng(1); M = np.array([1, -1, 0])
def mons(L):
    if min(L) < 0: return []
    return [(a, L[0] - a, b, L[1] - b, c, d, L[2] - c - d) for a in range(L[0] + 1) for b in range(L[1] + 1) for c in range(L[2] + 1) for d in range(L[2] + 1 - c)]
def poly(L): return {m: int(R.integers(1, p)) for m in mons(L)}
F = poly(NX); MAP = [poly([c - b for b, c in zip(x, C)]) for x in B]
def rank(A):
    A = A.copy() % p; r = 0
    for c in range(A.shape[1]):
        k = np.nonzero(A[r:, c])[0]
        if not len(k): continue
        k = k[0] + r; A[[r, k]] = A[[k, r]]; A[r] = A[r] * pow(int(A[r, c]), -1, p) % p; o = np.nonzero(A[:, c])[0]; o = o[o != r]; A[o] = (A[o] - A[o, c][:, None] * A[r]) % p; r += 1
        if r == len(A): break
    return r
def mult(src, f, ix, w):
    A = np.zeros((len(src), w), np.int64)
    for i, m in enumerate(src):
        for k, v in f.items(): A[i, ix[tuple(x + y for x, y in zip(m, k))]] += v
    return A % p
def sections(maps, src, tgt):
    """dim of the kernel of +H0(src_i) -> H0(tgt) on X; None if some H^0 is not polynomial"""
    for L in src + [tgt]:
        if h_amb([a - b for a, b in zip(L, NX)])[1]: return None
    t = mons(tgt); ix = {m: i for i, m in enumerate(t)}; rel = mons([a - b for a, b in zip(tgt, NX)]); S = [mons(s) for s in src]; h = sum(len(s) for s in S) - sum(len(mons([a - b for a, b in zip(s, NX)])) for s in src)
    if h == 0: return 0
    if not t: return h
    rows = [mult(rel, F, ix, len(t))] if rel else []; r0 = rank(rows[0]) if rel else 0; rows += [mult(s, f, ix, len(t)) for s, f in zip(S, maps) if len(s)]; return h - (rank(np.concatenate(rows)) - r0)
def coh(L): a, n = h_amb(L), h_amb([x - y for x, y in zip(L, NX)]); lo = [a[i] - n[i] for i in range(4)]; return dict(ambient=a, normal=n)
if __name__ == "__main__":
    add = lambda L, N: tuple(int(x + y) for x, y in zip(L, N)); out = {}
    for k in (0, -1, -2, 1):
        print("W M^%d" % k, "h0(W) =", sections(MAP, [add(b, k * M) for b in B], add(C, k * M)))
        for b in B + [C]: c = coh(add(b, k * M)); print("   ", add(b, k * M), "A", c["ambient"], "N", c["normal"], end=";")
        print()
    bad = {}; free = None; S = np.arange(.25, 12.01, .25); alive = np.ones(len(S), bool); unk = 0
    for N in it.product(range(-5, 6), range(-5, 6), range(-4, 5)):
        mu = np.array([np.einsum("ijk,i,j,k", T, np.array(N, float), [1, 1, s], [1, 1, s]) for s in S]); hit = mu <= 1e-9
        if not (hit & alive).any(): continue
        k = sections(MAP, [add(b, N) for b in B], add(C, N))
        if k is None: unk += 1; continue
        if k > 0: bad[N] = (k, S[hit & alive].tolist()[:3]); alive &= ~hit
    print("line sub-bundles found", bad, "surviving s", S[alive], "undecided twists", unk)
    json.dump(dict(B=B, C=C, destabilising={str(k): v for k, v in bad.items()}, surviving=S[alive].tolist(), undecided=unk), open(os.path.join(HERE, "..", "data", "toe_pass13109_candidate.json"), "w"), indent=1)
