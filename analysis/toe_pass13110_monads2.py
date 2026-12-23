"""Pass 13110, item 3: rank-4 bundles 0 -> W -> B1+..+B6 -> C1+C2 -> 0 on (2,2,3), M = O(1,-1,0): c1(W) = 2M, chi(W M^k) = -3 (k = -2..1), anomaly, necessary stability test, and mirror count from the long exact sequence with all maps of maximal rank."""
import itertools as it, json, os, time
import numpy as np
import toe_pass13109_monads as Z
g, T, M = Z.g, Z.T, Z.M; t0 = time.time()
def coh(L, C={}):
    L = tuple(int(x) for x in L)
    if L not in C:
        a, n = Z.h_amb(L), Z.h_amb([x - y for x, y in zip(L, Z.NX)]); r = [min(n[i], a[i]) for i in range(5)]          # maps N -> A of maximal rank
        C[L] = [a[i] - r[i] + n[i + 1] - r[i + 1] for i in range(4)]
    return C[L]
def mirrors(B, C):
    """sum over k of the excess min(h1, h2) of W M^k beyond the net three, maximal-rank estimate"""
    ex = []
    for k in (0, -1, -2, 1):
        b, c = (np.sum([coh(x + k * M) for x in Y], 0) for Y in (B, C)); r = np.minimum(b, c); h = b - r + np.r_[0, (c - r)[:3]]; ex.append([int(z) for z in h])
    return ex
def search(hi):
    L = np.array(list(it.product(range(-1, hi[0] + 1), range(-1, hi[1] + 1), range(-1, hi[2] + 1)))); X = np.stack([np.rint(Z.chi(L + k * M, g, T)) for k in (0, -1, -2, 1)], 1).astype(np.int64); K = np.c_[L, X].astype(np.int64); n = len(L); w = np.array([1, 97, 97**2, 97**3, 10007**2 * 13, 10007**3 + 7, 977**4 + 11], np.int64)
    tr = np.array(list(it.combinations_with_replacement(range(n), 3))); S = K[tr].sum(1); h = S @ w; o = np.argsort(h); hs = h[o]; goal = np.r_[2 * M, [-3] * 4]; res = set()
    for c in it.combinations_with_replacement(range(n), 2):
        if time.time() - t0 > 75: return L, res, False
        ok = ((L[c[0]] - L >= 0).all(1) & (L != L[c[0]]).any(1)) | ((L[c[1]] - L >= 0).all(1) & (L != L[c[1]]).any(1)); m = ok[tr].all(1)
        if m.sum() < 2: continue
        G = goal + K[list(c)].sum(0); q = (G - S[m]) @ w; a = np.searchsorted(hs, q); b = np.searchsorted(hs, q, side="right"); I = np.where(m)[0]
        for i in np.nonzero(b > a)[0]:
            for j in o[a[i]:b[i]]:
                if m[j] and (S[I[i]] + S[j] == G).all(): res.add((tuple(sorted((*tr[I[i]], *tr[j]))), c))
    return L, res, True
if __name__ == "__main__":
    L, res, done = search((2, 2, 2)); C2 = Z.C2 - np.array([0, 0, 9]); n1 = []; keep = []
    for b, c in res:
        B, C = L[list(b)], L[list(c)]
        if any((x == y).all() for x in B for y in C): continue
        v = -.5 * (sum(np.einsum("ijk,i,j->k", T, z - M / 2, z - M / 2) for z in B) - sum(np.einsum("ijk,i,j->k", T, z - M / 2, z - M / 2) for z in C))
        if (v <= C2 + 1e-9).all() and (v > 0).all(): n1.append((B, C, v))
    for B, C, v in n1:
        h = mirrors(B, C); keep.append(dict(B=B.tolist(), C=C.tolist(), c2=v.tolist(), h=h, mirrors=sum(min(z[1], z[2]) for z in h), end=sum(z[0] + z[3] for z in h)))
    keep.sort(key=lambda z: (z["end"] + z["mirrors"])); print("complete scan", done, "index", len(res), "anomaly", len(n1), "no end cohomology", sum(z["end"] == 0 for z in keep), "and no mirrors", sum(z["end"] == z["mirrors"] == 0 for z in keep)); [print(z) for z in keep[:6]]
    json.dump(dict(complete=done, index=len(res), anomaly=len(n1), best=keep[:20]), open(os.path.join(Z.HERE, "..", "data", "toe_pass13110_monads2.json"), "w"), indent=1)
