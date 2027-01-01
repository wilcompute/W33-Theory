"""Pass 13200 A: the missing piece of B - L.  the parallel packet composition_foundations_20270101/matter shows that the only field that can break B - L is a right handed neutrino N, which also breaks matter parity.
 then the fourth order couplings  N u d d ,  N Q L d ,  N L L e  become cubic couplings that break baryon or lepton number.  here they are computed exactly:  <x_i, y, z_k> = beta(x_i, y) z_k - beta(z_k, y) x_i , a vector in the dual of the three N.
 middle slot chosen so that both pair products are exact on the states used (heavy Higgs channels only open for heavy states)."""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13197_quartic as Q
import toe_pass13198_texture as X
P = H.P; PAIR = {("A", (1, 3), (0, 2, 0, 0, 0)), ("c", (0, 2, 0, 0, 1))}
class M(Q.M4):
    def lift(s, poly, c):
        """poly (dict of degree six monomials) = sum f_n beta_n + quintic * linear ; None if not exact"""
        T = [m for m in s.r.M[6] if Q.w(m) == c % 5]; ix = {m: i for i, m in enumerate(T)}; s.solve(T[0], c); R, lab = s.cache[c % 5]; rhs = np.zeros(len(T), np.int64)
        for m, v in poly.items(): rhs[ix[m]] = v % P
        if not rhs.any(): return {}
        Z, p = F.rref(np.c_[R.T, rhs[:, None]])
        if R.shape[0] in p: return None
        x = np.zeros(R.shape[0], np.int64)
        for a, q in zip(Z, p): x[q] = a[-1]
        return {lab[i]: int(x[i]) for i in np.nonzero(x)[0] if lab[i][0] != "Q"}
def mul(f, g):
    o = {}
    for a, x in f.items():
        for b, y in g.items(): k = F.add(a, b); o[k] = (o.get(k, 0) + x * y) % P
    return o
def charges(a, h): return dict(Q=a, u=h - a, d=-h - a, e=3 * a - h, L=-3 * a, N=h + 3 * a)
def basis(r, s, a, h):
    """bases of the families as polynomials, and the massless ones"""
    q = charges(a, h); B = {}
    for k, v in q.items(): p = r.piece(3, v + s.off); B[k] = [p[0][i] for i in p[4]]
    T = {k: v[:, :, 0] for k, v in H.tables(r, a, h).items()}; K = dict(Q=F.null(np.c_[T["up"], T["down"]].T, 3), u=F.null(T["up"], 3), d=F.null(T["down"], 3), L=F.null(np.c_[T["lepton"], T["neutrino"]].T, 3), e=F.null(T["lepton"], 3), N=F.null(T["neutrino"], 3)); pol = lambda k, V: [{m: int(c) for m, c in zip(B[k], v) if c} for v in V]; return q, {k: pol(k, np.eye(3, dtype=np.int64)) for k in q}, {k: pol(k, v) for k, v in K.items()}, [F.rank(v) for v in T.values()]
def triple(s, q, x, y, z, X_, Y_, Z_, same=False):
    """all <x_i, y_j, z_k>; returns tensor i j k n  (None entries where a pair is not exact)"""
    W = s.BCC(q[x] + q[y] + q[z] + 3 * s.off); n = len(W[3]); o = np.zeros((len(X_), len(Y_), len(Z_), n), np.int64); bad = 0; tim = lambda b, f: {t: v for t, v in mul2(b, f).items()}
    def mul2(b, f):
        o = {}
        for (n_, k), v in b.items():
            for m, c in f.items(): t = (n_, F.add(k, m)); o[t] = (o.get(t, 0) + v * c) % P
        return o
    for i, a in enumerate(X_):
        for j, b in enumerate(Y_):
            l1 = s.lift(mul(a, b), q[x] + q[y] + 2 * s.off)
            for k, c in enumerate(Z_):
                if same and k <= i: continue
                l2 = s.lift(mul(c, b), q[z] + q[y] + 2 * s.off)
                if l1 is None or l2 is None: bad += 1; continue
                d = mul2(l1, c)
                for t, v in mul2(l2, a).items(): d[t] = (d.get(t, 0) - v) % P
                o[i, j, k] = s.red(W, d)
                if same: o[k, j, i] = -o[i, j, k] % P
    return o, bad
OPS = dict(NQLd=("Q", "L", "d", False), Nudd=("d", "u", "d", True), NLLe=("L", "e", "L", True), QQQL=("Q", "Q", "Q", True), uude=("u", "e", "u", True))
def rk(t): return F.rank(t.reshape(-1, t.shape[-1])) if t.size else 0
def study(r, a, h):
    s = M(r); q, B, K, t = basis(r, s, a, h); o = dict(tables=t, light={k: len(v) for k, v in K.items()})
    for nm, (x, y, z, same) in OPS.items(): v, b = triple(s, q, x, y, z, K[x], K[y], K[z], same); o[nm] = dict(light=rk(v), bad=b); v, b = triple(s, q, x, y, z, B[x], B[y], B[z], same); o[nm].update(all=rk(v), all_bad=b)
    return o
if __name__ == "__main__":
    o = []
    for sd in (1, 2, 3): r = X.build(1, PAIR, sd); o.append(dict(seed=sd, **study(r, 2, 2))); print(o[-1], flush=True)
    json.dump(o, open("../data/toe_pass13200_parity.json", "w"), indent=1)
