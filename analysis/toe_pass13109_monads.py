"""Pass 13109. (a) three-family rank-4 monads 0 -> W -> B1+..+B5 -> C -> 0 on X = (2,2,3) in P1 x P1 x P2, where M = O(1,-1,0) gives three up-type partner pairs; conditions c1(W) = 2M, chi(W M^k) = -3 for k = -2..1, anomaly, a NECESSARY stability test with line bundles.
(b) rank-3 monads on the quintic: number of degenerate points in P^4 against the number of families."""
import itertools as it, json, math, os
import numpy as np
from toe_pass13108_onegeometry import GEO, tens, chi, HERE
g = GEO["P2"]; T = tens(g); M = np.array([1, -1, 0]); NX = (2, 2, 3); C2 = np.array(g["c2"])
def h_amb(L, i=None):
    p = lambda k: (max(k + 1, 0), max(-k - 1, 0)); q = lambda k: (math.comb(k + 2, 2) if k >= 0 else 0, 0, math.comb(-k - 1, 2) if k <= -3 else 0); h = [0] * 5
    for (a, u), (b, v), (c, w) in it.product(enumerate(p(L[0])), enumerate(p(L[1])), enumerate(q(L[2]))): h[a + b + c] += u * v * w
    return h
H0 = {}
def h0(L):
    """(lower, upper) bound of h^0(X, L) from Koszul"""
    L = tuple(int(x) for x in L)
    if L not in H0: a, n = h_amb(L), h_amb([x - y for x, y in zip(L, NX)]); lo = a[0] - n[0] + max(0, n[1] - a[1]); H0[L] = (lo, a[0] - n[0] + n[1])
    return H0[L]
def search(lo=(-1, -2, -1), hi=(3, 2, 2), target=3):
    L = np.array(list(it.product(*[range(a, b + 1) for a, b in zip(lo, hi)]))); X = np.stack([np.rint(chi(L + k * M, g, T)) for k in (0, -1, -2, 1)], 1).astype(int); K = np.c_[L, X]; N = len(L); goal = np.r_[2 * M, [-target] * 4]; out = []
    for c in range(N):
        ok = np.where((L[c] - L >= 0).all(1) & (L[c] != L).any(1))[0]      # every map is a polynomial of non-negative degree
        if len(ok) < 5 and len(ok) == 0: continue
        n = len(ok); I, J = np.triu_indices(n); P = K[ok[I]] + K[ok[J]]; tab = {}
        for a, row in enumerate(map(tuple, P)): tab.setdefault(row, []).append(a)
        for s in range(n):
            for a, row in enumerate(map(tuple, goal + K[c] - K[ok[s]] - P)):
                for b in tab.get(row, ()):
                    out.append((tuple(sorted((ok[s], ok[I[a]], ok[J[a]], ok[I[b]], ok[J[b]]))), c))
    return L, sorted(set(out))
def c2V(B, C): D = lambda v: np.einsum("ijk,i,j->k", T, v, v); S = lambda Z: sum(D(z - M / 2) for z in Z); return -.5 * (S(B) - S([C]))
TW = [np.array(t) for t in it.product(range(-4, 5), range(-4, 5), range(-3, 4))]
def unstable(B, C, s):
    """a line bundle N^-1 inside W (or N^-1 inside W*) with non-negative slope at t = (1,1,s), forced by counting sections"""
    t = np.array([1, 1, s]); mu = np.einsum("ijk,j,k->i", T, t, t)
    for N in TW:
        if N @ mu <= 1e-9 and (sum(h0(N + b)[0] for b in B) - h0(N + C)[1] > 0 or sum(h0(N - b)[0] for b in B) - h0(N - C)[1] > 0): return True
    return False
def quintic():
    """rank 3, B = sum O(b_i), C = sum O(c_j), c1 = 0, positive entries, c2 <= c2(TX) = 10; points = degree of the degeneracy locus in P^4; families = |ch3|"""
    out = []
    for r in range(1, 6):
        for c in it.combinations_with_replacement(range(2, 7), r):
            for b in it.combinations_with_replacement(range(1, max(c)), r + 3):
                if sum(b) != sum(c) or any(x >= y for x, y in zip(sorted(b)[::-1][:r], sorted(c)[::-1])): continue
                p = lambda k: sum(x**k for x in b) - sum(x**k for x in c); c2 = -p(2) / 2
                if c2 > 10: continue
                ser = np.zeros(5); ser[0] = 1         # c(B* - C*) = prod(1 - b h) / prod(1 - c h)
                for x in b: ser = np.convolve(ser, [1, -x])[:5]
                for x in c: ser = np.convolve(ser, [float(x)**k for k in range(5)])[:5]
                out.append(dict(B=b, C=c, c2=c2, families=-5 * p(3) / 6, points=float(ser[4])))
    return out
if __name__ == "__main__":
    Q = quintic(); print("quintic rank 3:", len(Q))
    for q in Q: print(q)
    L, R = search(); print("monads with the right indices", len(R)); good = []
    for b, c in R:
        B, C = L[list(b)], L[c]; v = c2V(B, C)
        if (v <= C2 - np.array([0, 0, 9]) + 1e-9).all() and (v > 0).all(): good.append((B, C, v))
    st = []
    for B, C, v in good:
        S = [s for s in (.2, .5, 1, 2, 5) if not unstable(B, C, s)]
        if S: st.append(dict(B=B.tolist(), C=C.tolist(), c2=v.tolist(), t=S))
    print("anomaly allowed", len(good), "pass the necessary stability test", len(st)); [print(x) for x in st[:8]]
    json.dump(dict(quintic=Q, index=len(R), anomaly=len(good), stable_necessary=st), open(os.path.join(HERE, "..", "data", "toe_pass13109_monads.json"), "w"), indent=1, default=float)
