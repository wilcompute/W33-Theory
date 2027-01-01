"""Pass 13202 B: the search turned around.  the up type Higgs is a functional on polynomials of degree six, that is one sextic F in the slice variables x1..x4 with clock weight W = h + 2 sh (Macaulay's inverse system).
 all tables of this Higgs are blocks of ONE matrix: cubics of weight k against cubics of weight W - k (4 x 4).  up: k = a + sh,  neutrino: k = -3a + sh.
 step 1: every set of monomials of F with random coefficients: ranks of all blocks (each must be at most 3, since one cubic of each weight vanishes).  wanted: up >= 2, neutrino <= 1."""
import collections, itertools, json
import numpy as np
M3 = [m for m in itertools.product(range(4), repeat=4) if sum(m) == 3]; M6 = [m for m in itertools.product(range(7), repeat=4) if sum(m) == 6]; w = lambda m: sum((i + 1) * k for i, k in enumerate(m)) % 5; B3 = [[m for m in M3 if w(m) == k] for k in range(5)]
def blocks(W):
    T = [m for m in M6 if w(m) == W]; ix = {m: i for i, m in enumerate(T)}; return T, {k: np.array([[ix[tuple(a + b for a, b in zip(x, y))] for y in B3[(W - k) % 5]] for x in B3[k]]) for k in range(5)}
def scan(W, seed=1):
    """ranks of the blocks k = 0..4 for all supports, as an array (2^n, 5)"""
    T, I = blocks(W); n = len(T); g = np.random.default_rng(seed); v = g.uniform(.5, 1.5, n) * g.choice([-1, 1], n); S = ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1).astype(np.int8); o = np.zeros((2 ** n, 5), np.int8)
    for k in range(5):
        if (W - k) % 5 < k: o[:, k] = o[:, (W - k) % 5]; continue
        for s in range(0, 2 ** n, 2 ** 15): o[s:s + 2 ** 15, k] = (np.linalg.svd((S[s:s + 2 ** 15] * v)[:, I[k]], compute_uv=False) > 1e-9).sum(1)
    return T, o
if __name__ == "__main__":
    out = {}
    for sh in (0, 1):
        for h in range(1, 5):
            W = (h + 2 * sh) % 5; T, o = scan(W); ok = (o.max(1) <= 3)
            for a in range(1, 5):
                if 2 * a % 5 in (h, 5 - h): continue
                u, n = o[:, (a + sh) % 5], o[:, (-3 * a + sh) % 5]; J = collections.Counter(map(tuple, np.c_[u, n][ok].tolist())); g = ok & (u >= 2) & (n <= 1); out[str((sh, h, a))] = dict(W=W, monomials=len(T), allowed=int(ok.sum()), good=int(g.sum()), joint={str(k): v for k, v in sorted(J.items())}); print(sh, h, a, "W", W, len(T), "allowed", ok.sum(), "good", g.sum(), {k: v for k, v in sorted(J.items()) if k[0] >= 2 and k[1] <= 1}, flush=True)
    json.dump(out, open("../data/toe_pass13202_sextic.json", "w"), indent=1)
