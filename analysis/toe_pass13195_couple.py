"""Pass 13195 C: all cubic couplings at full height, exact mod p.
 up:    ten ten five   -> coker( B C -> S2 C ), charge 2.
 down:  ten fivebar fivebar.  product ten x fivebar in H2(wedge3 V'), dual to the five bars.  contains  Q d L / Q d Hd / e L L / e L Hd  and  u d d .
 proton rule: u d d must vanish; Q d L vanishes for a choice of three L when the products span at most (number of Hd) directions."""
import itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13195_five as G
Q5 = [(tuple(5 * (i == j) for j in range(5)), 1) for i in range(5)]       # the quintic (Fermat), charge 0
def tenmodes(b, c):
    B = [(b.db[j], b.sb[j]) for j in range(b.n)]; C = [(2, t) for t in b.ga]; D = [[(i, b.f[i][j]) for i in range(b.nc)] for j in range(b.n)]; A, _, T = b.linear(B, C, D, 0, c); p = F.rref(A)[1] if len(A) else []; L = list(T); return [L[k] for k in range(len(L)) if k not in p]
def up(b):
    A, _, T, S2, CC = b.mat(2, 1, 2); K = F.null(A, len(T)) if len(A) else np.eye(len(T), dtype=np.int64); ix = {t: n for n, t in enumerate(CC)}; X, Y = tenmodes(b, 2), tenmodes(b, 0)
    return [np.array([[int(k[T[ix[0, (), tuple(sorted((i, j)))], F.add(p, q)]]) for j, q in Y] for i, p in X]) for k in K]
def reduce_(R, piv, v):
    v = v.copy() % F.P
    for r, p in zip(R, piv):
        if v[p]: v = (v - v[p] * r) % F.P
    return v
def bars(b, c):                                                            # representatives of H1(wedge2 V') in B C sections, as sparse dicts {(basis element, monomial): coefficient}
    A0, _, T0, _, S1 = b.mat(2, 0, c); A1, B1, _, S, _ = b.mat(2, 1, c); o = [T0[v] for v in B1]; Z = F.null(A1.T, len(B1)); I = A0[:, o]; R, piv = F.rref(I) if len(I) else (np.zeros((0, len(B1)), np.int64), []); out = []
    for z in Z:
        v = reduce_(R, piv, z)
        if v.any():
            p = np.nonzero(v)[0][0]; v = v * pow(int(v[p]), -1, F.P) % F.P; R = np.r_[R, v[None]]; piv = list(piv) + [p]; out.append({(S[B1[k][0]], B1[k][1]): int(v[k]) for k in np.nonzero(v)[0]})
    return out
class Three:                                                              # row zero of H2(wedge3 V') for one charge
    def __init__(s, b, c):
        A, _, T, _, S2 = b.mat(3, 1, c); E = []
        for n, t in enumerate(S2):
            d, sh = b.mod(t)
            for m in (F.MO[d - 5] if d >= 5 else []):
                if (F.w(m) + sh) % 5 == c:
                    v = np.zeros(len(T), np.int64)
                    for e, x in Q5: v[T[n, F.add(m, e)]] = x
                    E.append(v)
        s.b, s.T, s.ix = b, T, {t: n for n, t in enumerate(S2)}; s.R, s.p = F.rref(np.r_[A, np.array(E)] if E else A); s.free = [k for k in range(len(T)) if k not in set(s.p)]
    def prod(s, t, z):
        v = np.zeros(len(s.T), np.int64); i, m = t
        for ((x, J, K), q), c in z.items(): k = s.T[s.ix[x, J, tuple(sorted(K + (i,)))], F.add(m, q)]; v[k] = (v[k] + c) % F.P
        # vectorised reduction
        return (v[s.free] - v[s.p] @ s.R[:, s.free]) % F.P
def down(b):
    T = {k: tenmodes(b, c) for k, c in (("Q", 2), ("u", 0), ("e", 4))}; D, L = bars(b, 4), bars(b, 2); W1, W4 = Three(b, 1), Three(b, 4)
    qd = np.array([[W1.prod(t, z) for z in D] for t in T["Q"]]); el = np.array([[W1.prod(t, z) for z in L] for t in T["e"]]); ud = np.array([[W4.prod(t, z) for z in D] for t in T["u"]]); ql = np.array([[W4.prod(t, z) for z in L] for t in T["Q"]])
    f = lambda a: F.rank(a.reshape(-1, a.shape[-1])); return dict(nd=len(D), nL=len(L), span_QdL=f(qd), span_eLL=f(el), span_together=F.rank(np.r_[qd.reshape(-1, qd.shape[-1]), el.reshape(-1, el.shape[-1])]), span_udd=f(ud), span_QLd=f(ql)), dict(qd=qd, el=el, ud=ud, ql=ql)
CASES = {"A": ((0, 1, 2, 3, 3), (3, 3, 4)), "B": ((1, 1, 2, 2, 3), (0, 2, 3)), "C": ((0, 1, 1, 2, 2), (0, 3, 4))}
if __name__ == "__main__":
    F.P = int(sys.argv[2]) if len(sys.argv) > 2 else 101; t0 = time.time(); o = {}
    for k in sys.argv[1]:
        be, ga = CASES[k]
        for s in (1, 2):
            b = G.W(be, (0, 4, 2, 3), ga, np.random.default_rng(s)); u = up(b); d, _ = down(b); r = dict(check=b.check(), spec=b.spec(), up=[F.rank(y) for y in u], down=d, coker=[b.coker(j) for j in (2, 3)]); o[s] = r; print(k, F.P, s, r, round(time.time() - t0), flush=True)
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/cp_%s_%d.json" % (sys.argv[1], F.P), "w"))
