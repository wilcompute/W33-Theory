"""Pass 13204 F: strict checks for one full seven term member, at the same prime at which its couplings are computed (method of the parallel BICUBIC_GEOM.md).
 smooth: two cubics and all 2x2 minors of their gradients contain every polynomial of degree ten.  free: on each of the three lines of equal clock weight the two cubics have no common zero (resultant).  field: f_0..f_6 and the cubics contain every polynomial of degree d.
 lift: every step of the construction is linear algebra with free integers, so the member is the reduction of one with rational numbers;  full rank mod p implies full rank there."""
import sys, json, itertools
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_cubics as Q
import toe_pass13203_down as D
import toe_pass13204_slow as L
wt, add = D.wt, D.add
def full(gens, d, c, p, seed=0):
    M = [m for m in F.mons(d, 6) if wt(m) == c]; ix = {m: i for i, m in enumerate(M)}; rows = []
    for g in gens:
        e = sum(next(iter(g))); k = wt(next(iter(g)))
        for m in F.mons(d - e, 6):
            if (wt(m) + k - c) % 3 == 0: rows.append(([ix[add(m, n)] for n in g], list(g.values())))
    n = len(M); r = np.random.default_rng(seed); C = np.zeros((n + 8, n))
    for t in range(0, len(rows), 500):
        X = np.zeros((len(rows[t:t + 500]), n))
        for i, (a, b) in enumerate(rows[t:t + 500]): X[i, a] = b
        C = (C + r.integers(0, p, (n + 8, len(X))).astype(float) @ X) % p
    return n, int(F.rank(C.astype(np.int64))), len(rows)
def d(f, i, p):
    o = {}
    for m, x in f.items():
        if m[i]: k = list(m); k[i] -= 1; o[tuple(k)] = x * m[i] % p
    return o
def resultant(a, b, p):
    """binary cubics with coefficients a[0..3], b[0..3]"""
    S = np.zeros((6, 6), np.int64)
    for i in range(3): S[i, i:i + 4] = a; S[i + 3, i:i + 4] = b
    return int(F.rank(S % p)) == 6
def run(s, seed=1, p=32003):
    L.setp(p); q, b, v = D.build(s, 2, seed); g = [[d(f, i, p) for i in range(6)] for f in v.p]; mn = [Q.plus((1, Q.mul(g[0][i], g[1][j])), (-1, Q.mul(g[0][j], g[1][i]))) for i, j in itertools.combinations(range(6), 2)]; mn = [x for x in mn if x]; free = []
    for w in range(3): i, j = w, w + 3; free.append(resultant(*[[f.get(tuple((3 - k) * (t == i) + k * (t == j) for t in range(6)), 0) for k in range(4)] for f in v.p], p))
    sm = [full(v.p + mn, 10, c, p) for c in range(3)]; un = [full(v.p + v.f, 5, c, p) for c in range(3)]; return dict(support=s, seed=seed, prime=p, identity=v.ok(), smooth=[x[:2] for x in sm], smooth_ok=all(x[0] == x[1] for x in sm), free=free, field=[x[:2] for x in un], field_ok=all(x[0] == x[1] for x in un))
if __name__ == "__main__":
    o = [run(int(s)) for s in sys.argv[1:]]; [print(x) for x in o]; json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/closure_%s.json" % "_".join(sys.argv[1:]), "w"), indent=1)
