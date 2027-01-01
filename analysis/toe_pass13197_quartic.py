"""Pass 13197 J: fourth order proton couplings of the recipe without left overs (rank four, SO(10)):  families i,j,k with  c_i c_j = d beta_ij  (no massless triplet),  closed combination  beta_ij c_k - beta_ik c_j  in H2(wedge3 V).
 control: the same machine applied to family x Higgs, which must reproduce nonzero masses."""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_ring as A
import toe_pass13197_higgs as H
P = A.P; MO = F.MO; w, add = F.w, F.add; neg = lambda f: {k: -v % P for k, v in f.items()}
class M4:
    """everything modulo l: then V restricted data: b_0..b_4 (degree 0, maps c_i), slice ring S/(quintic).  the free O(2), l pair drops out, and a remains with g = x (the l entry vanishes)."""
    def __init__(s, r): s.r = r; s.f = list(r.c); s.X = r.X + [r.j]; s.off = r.sh - r.j; s.g = [{tuple(int(k == i) for k in range(5)): 1} if i != r.j else None for i in s.X]; s.sh = [s.r.ch[n] for n in range(5)]
    def space(s, names, d, c, sh): T = [(n, m) for n in names for m in s.r.M[d] if (w(m) + sh(n) - c) % 5 == 0]; return T, {x: i for i, x in enumerate(T)}
    def BCC(s, c):
        """B C2 modulo wedge2B C + A C2 + quintic;  charges counted as monomial charge of the total product: b_i carries ch_i"""
        ch = s.sh; T, ix = s.space(range(5), 6, c, lambda n: ch[n]); R = []
        def put(d): v = np.zeros(len(T), np.int64); [v.__setitem__(ix[k], a % P) for k, a in d.items()]; R.append(v)
        for i, j in itertools.combinations(range(5), 2):
            for m in s.r.M[3]:
                if (w(m) + ch[i] + ch[j] - c) % 5 == 0: put({**{(j, add(m, k)): a for k, a in s.f[i].items()}, **{(i, add(m, k)): -a for k, a in s.f[j].items()}})
        for m in s.r.M[5]:
            if (w(m) + s.r.sh - c) % 5 == 0: put({(n, add(m, next(iter(g)))): 1 for n, g in enumerate(s.g) if g})
        for n in range(5):
            for m in s.r.M[1]:
                if (w(m) + ch[n] - c) % 5 == 0: put({(n, add(m, k)): a for k, a in s.r.Q.items()})
        Rr, p = F.rref(np.array(R)); q = set(p); return ix, Rr, p, [k for k in range(len(T)) if k not in q]
    def red(s, q, d):
        v = np.zeros(len(q[0]), np.int64)
        for k, a in d.items(): v[q[0][k]] = (v[q[0][k]] + a) % P
        return (v[q[3]] - v[q[2]] @ q[1][:, q[3]]) % P
    def solve(s, mono, c):
        """monomial of degree 6 = sum c_j beta_j + quintic * linear"""
        T = [m for m in s.r.M[6] if w(m) == c % 5]; ix = {m: i for i, m in enumerate(T)}
        if c % 5 not in s.__dict__.setdefault("cache", {}):
            R, lab = [], []
            for n in range(5):
                for m in s.r.M[3]:
                    if (w(m) + s.sh[n] - c) % 5 == 0: v = np.zeros(len(T), np.int64); [v.__setitem__(ix[add(m, k)], a) for k, a in s.f[n].items()]; R.append(v); lab.append((n, m))
            for m in s.r.M[1]:
                if w(m) == c % 5: v = np.zeros(len(T), np.int64); [v.__setitem__(ix[add(m, k)], a) for k, a in s.r.Q.items()]; R.append(v); lab.append(("Q", m))
            s.cache[c % 5] = (np.array(R), lab)
        R, lab = s.cache[c % 5]; rhs = np.zeros(len(T), np.int64); rhs[ix[mono]] = 1; X, p = F.rref(np.c_[R.T, rhs[:, None]])
        if R.shape[0] in p: return None
        x = np.zeros(R.shape[0], np.int64)
        for a, q in zip(X, p): x[q] = a[-1]
        return {lab[i]: int(x[i]) for i in np.nonzero(x)[0] if lab[i][0] != "Q"}
def study(r, a, h):
    s = M4(r); off = s.off; B = lambda c: (lambda p: [p[0][i] for i in p[4]])(r.piece(3, c + off)); q = dict(Q=a, u=h - a, d=-h - a, e=3 * a - h, L=-3 * a); o = {}
    tim = lambda z, m: {(n, add(k, m)): v for (n, k), v in z.items()}
    def sub(x, y): o = dict(x); [o.__setitem__(k, (o.get(k, 0) - v) % P) for k, v in y.items()]; return o
    for nm, x, y, z in (("QQQL", "Q", "Q", "Q"), ("uude", "u", "e", "u")):
        X, Y, Zz = B(q[x]), B(q[y]), B(q[z]); c2, c3 = q[x] + q[y] + 2 * off, q[x] + q[y] + q[z] + 3 * off; W = s.BCC(c3); R = []; bad = 0
        for i, k in itertools.combinations(range(len(X)), 2):
            for j in range(len(Y)):
                p1, p2 = s.solve(add(X[i], Y[j]), c2), s.solve(add(X[k], Y[j]), c2)
                if p1 is None or p2 is None: bad += 1; continue
                R.append(s.red(W, sub(tim(p1, X[k]), tim(p2, X[i]))))
        o[nm] = dict(rank=F.rank(np.array(R)) if R else 0, n=len(R), not_exact=bad, room=len(W[3]))
    return o
if __name__ == "__main__":
    o = []
    for sh, c, hh in ((1, 2, 2), (1, 2, 3), (0, 1, 1), (1, 1, 1)):
        for seed in range(1, 9):
            L = H.Line(0, sh, seed); t, *_ = H.roots(L, c + 2 * sh)
            if t: break
        r = L.at(t[0])
        for a in range(1, 5):
            if 2 * a % 5 in (hh, -hh % 5): continue
            o.append(dict(sh=sh, c=c, h=hh, a=a, seed=seed, **study(r, a, hh))); print(o[-1], flush=True)
    json.dump(o, open("../data/toe_pass13197_quartic.json", "w"), indent=1)
