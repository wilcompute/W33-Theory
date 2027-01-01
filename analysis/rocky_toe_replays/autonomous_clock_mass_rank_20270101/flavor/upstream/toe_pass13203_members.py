"""Pass 13203 E: for every quartic F that passed, build the recipe on the slice and count: matter R_2, light fives R_4, tears (R_6, R_7 must be empty).
 w = 0: the sum of z_i f_i is the first cubic (shift 0).  w = 2: shift 1, the sum has to vanish."""
import sys, json, collections
import numpy as np
import toe_pass13194_four as F
import toe_pass13203_quartic as S
P = F.P; sl, add, wt, WT = S.sl, S.add, S.wt, S.WT
def poly(M, v): return {m: int(x) % P for m, x in zip(M, v) if int(x) % P}
def kill(q, w, d, c): M, D = sl(d, c), sl(4 - d, w - c); return M, np.array(F.null(np.array([[q.get(add(m, n), 0) for m in M] for n in D], np.int64), len(M)), np.int64).reshape(-1, len(M))
def dim(gens, d):
    """dimension of degree d by charge, modulo the generators (poly, degree, charge)"""
    o = []
    for c in range(3):
        M = sl(d, c); ix = {m: i for i, m in enumerate(M)}; R = []
        for f, e, k in gens:
            if e > d: continue
            for n in sl(d - e, c - k):
                v = np.zeros(len(M), np.int64)
                for m, x in f.items(): v[ix[add(m, n)]] = x
                R.append(v)
        o.append(len(M) - (F.rank(np.array(R)) if R else 0))
    return o
def member(w, q, r):
    sh = {0: 0, 2: 1}[w]; z = [tuple(int(i == j) for j in range(5)) for i in range(5)]; rn = lambda n: r.integers(1, P, n); K = {c: kill(q, w, 2, c) for c in range(3)}; mix = lambda M, B: poly(M, rn(len(B)) @ B % P); M3, B3 = kill(q, w, 3, 0)
    if sh == 0: f = [mix(*K[-WT[i] % 3]) for i in range(5)]; p = [None, mix(M3, B3)]
    else:
        M = sl(3, sh); ix = {m: i for i, m in enumerate(M)}; R = []; lab = []
        for i in range(5):
            Mi, Bi = K[(sh - WT[i]) % 3]
            for b in Bi:
                v = np.zeros(len(M), np.int64)
                for m, x in zip(Mi, b): v[ix[add(m, z[i])]] = x
                R.append(v); lab.append((i, b))
        N = np.array(F.null(np.array(R).T, len(R)), np.int64).reshape(-1, len(R))
        if not len(N): return None
        y = rn(len(N)) @ N % P; f = [np.zeros(len(K[(sh - WT[i]) % 3][0]), np.int64) for i in range(5)]
        for (i, b), a in zip(lab, y): f[i] = (f[i] + a * b) % P
        f = [poly(K[(sh - WT[i]) % 3][0], f[i]) for i in range(5)]; p = [mix(M3, B3), mix(M3, B3)]
    f.append(mix(*K[sh])); g = [(a, 2, (sh - t) % 3) for a, t in zip(f, WT + (0,))] + [(a, 3, 0) for a in p if a]; return dict(f=f, p=p, sh=sh, gens=g)
def load(w): return sorted(tuple(x) for k in range({0: 2, 2: 3}[w]) for x in np.load("C:/Users/wiljd/AppData/Local/Temp/quartic_%d_%d.npy" % (w, k)).tolist())
if __name__ == "__main__":
    w, part, parts = map(int, sys.argv[1:4]); M = S.setup(w)[0]; C = collections.Counter(); keep = []; L = [x for x in load(w) if x[2]]; r = np.random.default_rng(1320350 + part)
    for s, r0, r1 in L[part::parts]:
        q = {m: int(r.integers(1, P)) for i, m in enumerate(M) if s >> i & 1}; b = member(w, q, r)
        if b is None: C["no relation"] += 1; continue
        d2 = dim(b["gens"], 2)
        if d2 != [3, 3, 3]: C["matter %s" % d2] += 1; continue
        if any(dim(b["gens"], 7)): C["torn"] += 1; continue
        d4 = dim(b["gens"], 4); C[str((r1, r0, "fives", d4))] += 1; keep.append((s, r0, r1, d4))
    print(w, part, len(L), C.most_common(12), flush=True); json.dump([dict(C), keep], open("C:/Users/wiljd/AppData/Local/Temp/members_%d_%d.json" % (w, part), "w"))

