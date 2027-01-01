"""Pass 13203 D: Higgs first for the SU(5) recipe on two cubics / Z3.  every set of monomials of the quartic F (slice variables z1..z5, weights 1 2 0 1 2) with random coefficients.
 both blocks (self paired 5x5, and the pair up-quark block 5x5) must have rank at most three, because two quadrics of every charge vanish."""
import sys, itertools, json, collections
import numpy as np
WT = (1, 2, 0, 1, 2); wt = lambda m: sum(a * b for a, b in zip(WT, m)) % 3; MO = {d: [m for m in itertools.product(range(d + 1), repeat=5) if sum(m) == d] for d in range(8)}; sl = lambda d, c: [m for m in MO[d] if wt(m) == c % 3]; add = lambda a, b: tuple(x + y for x, y in zip(a, b))
def setup(w, seed=1):
    M = sl(4, w); ix = {m: i for i, m in enumerate(M)}; k0 = 2 * w % 3; k1 = (k0 + 1) % 3; J = [np.array([[ix[add(a, b)] for b in sl(2, w - k)] for a in sl(2, k)]) for k in (k0, k1)]; g = np.random.default_rng(seed); return M, J, g.uniform(.5, 1.5, len(M)) * g.choice([-1, 1], len(M))
def perms(M, w):
    o = []; ix = {m: i for i, m in enumerate(M)}
    for q in itertools.permutations(range(5)):
        if [WT[i] for i in q] == list(WT) or (w == 0 and [-WT[i] % 3 for i in q] == list(WT)): o.append([ix[tuple(m[i] for i in q)] for m in M])
    return np.array(o)
def scan(w, part, parts):
    M, J, v = setup(w); n = len(M); G = perms(M, w); out = []; step = 2 ** 16; bits = 1 << np.arange(n)
    for s in range(part * step, 2 ** n, parts * step):
        N = np.arange(s, min(s + step, 2 ** n)); S = ((N[:, None] >> np.arange(n)) & 1).astype(np.int8); mn = np.min([(S[:, g] * bits).sum(1) for g in G], 0); k = mn == N; N, S = N[k], S[k]
        for j in J:
            if not len(N): break
            r = np.linalg.svd((S * v)[:, j], compute_uv=False); r = (r > 1e-9).sum(1); k = r <= 3; N, S = N[k], S[k]; 
            if j is J[0]: r0 = r[k]
            else: r0 = r0[k]; r1 = r[k]
            if not len(N): break
        else: out += list(zip(N.tolist(), r0.tolist(), r1.tolist()))
    return M, out
if __name__ == "__main__":
    w, part, parts = map(int, sys.argv[1:4]); M, o = scan(w, part, parts); print(w, part, len(M), len(o), collections.Counter((a, b) for _, a, b in o)); np.save("C:/Users/wiljd/AppData/Local/Temp/quartic_%d_%d.npy" % (w, part), np.array(o))

