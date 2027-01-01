"""Pass 13198 A: symmetry behind the Higgs condition.  extra diagonal symmetries of order m act on the slice coordinates with weights u; the five cubics and the quintic are required to be eigenvectors.
 for each pattern of allowed monomials (generic coefficients): families, Higgs modes, smoothness (R_7 = 0), ranks of the four tables.  a Higgs pair that is there for generic coefficients is forced by the symmetry."""
import json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_ring as A
import toe_pass13197_higgs as H
P = A.P
def build(sh, m, u, s, s5, q, seed):
    r = A.R(0, sh, seed); W = lambda k: sum(a * b for a, b in zip(u, k)) % m; z = lambda i: {tuple(int(k == i) for k in range(5)): 1}
    cut = lambda f, c: {k: v for k, v in f.items() if W(k) == c % m}
    for (a, b), f in r.A.items(): r.A[a, b] = cut(f, s - u[a] - u[b])
    c = [F.sum_([F.mul(r.A[i, k], z(k)) if i < k else {x: -v % P for x, v in F.mul(r.A[k, i], z(k)).items()} for k in r.X if k != i]) for i in r.X]; r.c = [{k: v for k, v in f.items() if v} for f in c] + [cut(r.c[4], s5)]; r.Q = cut(r.Q, q); return r
def judge(r):
    if not all(r.c) or not r.Q or r.dims(3) != [3] * 5: return None
    if sum(r.dims(7)): return None
    return H.spectrum(r)
def ranks(T): return [F.rank(v.reshape(-1, v.shape[2])) and max(F.rank(sum(int(x) * v[:, :, i] for i, x in enumerate(np.random.default_rng(1).integers(1, P, v.shape[2]))) % P) for _ in (0,)) if v.size else 0 for v in T.values()]
if __name__ == "__main__":
    part, sec = int(sys.argv[1]), float(sys.argv[2]); g = np.random.default_rng(part); t0 = time.time(); seen = set(); o = []; n = ok = 0
    while time.time() - t0 < sec:
        m = int(g.integers(2, 9)); sh = int(g.integers(0, 2)); u = (0, *map(int, g.integers(0, m, 4))); s, s5, q = map(int, g.integers(0, m, 3)); r = build(sh, m, u, s, s5, q, 7); key = (sh, tuple(frozenset(c) for c in r.c), frozenset(r.Q))
        if key in seen: continue
        seen.add(key); n += 1; x = judge(r)
        if x is None: continue
        ok += 1; h = x["higgs"]
        if sum(h[1:]) == 0: continue
        d = dict(sh=sh, m=m, u=u, s=s, s5=s5, q=q, higgs=h, size=[sum(map(len, r.c)), len(r.Q)]); d["tables"] = []
        for c in (1, 2):
            if h[c] == 1 and h[3 - c] == 0:
                for hh in (c, 5 - c):
                    for a in range(1, 5):
                        if 2 * a % 5 not in (hh, 5 - hh): d["tables"].append((a, hh, [F.rank(v[:, :, 0]) for v in H.tables(r, a, hh).values()]))
        o.append(d)
    json.dump(dict(n=n, smooth=ok, found=o), open("C:/Users/wiljd/AppData/Local/Temp/sym_%d.json" % part, "w")); print(part, n, ok, len(o), sum(bool(d["tables"]) for d in o))
