"""Pass 13203 F: the whole spectrum and ALL couplings of a member of the SU(5) recipe on two cubics / Z3 (shift 1), in the six full variables, mod p.
 tens = coker(B -> C), bars = H1(wedge2 V), coupling 10 5bar 5bar = product in the top group of wedge5 V (one number), 10 10 5 = the quartic F."""
import sys, json, itertools
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_cubics as Q
import toe_pass13203_quartic as S
import toe_pass13203_members as E
P = F.P; MO = Q.MO; W = Q.W; wt = Q.wt; add = Q.add
MO.update({d: F.mons(d, 6) for d in (7, 8)})
def inverse(K):
    n = len(K); M = np.hstack([K % P, np.eye(n, dtype=np.int64)])
    for i in range(n):
        k = i + np.nonzero(M[i:, i])[0][0]; M[[i, k]] = M[[k, i]]; M[i] = M[i] * pow(int(M[i, i]), -1, P) % P; z = M[:, i].copy(); z[i] = 0; M = (M - np.outer(z, M[i])) % P
    return M[:, n:]
def null_random(A, k, seed=5, step=64):
    """k random vectors lam with A lam = 0 mod p: forward elimination by panels, then substitution from the right"""
    A = A.astype(np.float64) % P; n = A.shape[1]; U = []; c = 0; g = np.random.default_rng(seed)
    while c < n and len(A):
        e = min(c + step, n); w = e - c; Y = A[:, :w].copy(); free = np.ones(len(A), bool); order, cols = [], []
        for j in range(w):
            h = np.nonzero(Y[:, j])[0]; h = h[free[h]]
            if not len(h): continue
            q = h[0]; h = h[1:]; free[q] = False; inv = pow(int(Y[q, j]), -1, P); Y[q] = Y[q] * inv % P; Y[h] = (Y[h] - np.outer(Y[h, j], Y[q])) % P; order.append(q); cols.append(j)
        if order:
            K = inverse(A[np.ix_(order, cols)].astype(np.int64)).astype(float); R = K @ A[order] % P; B = A[free]; L = B[:, cols]; A = (B[:, w:] - L @ R[:, w:]) % P; U.append((c, cols, R)); A = A[A.any(1)]
        else: A = A[:, w:]
        c = e
    lam = g.integers(0, P, (n, k)).astype(float); nfree = n - sum(len(u[1]) for u in U)
    for c, cols, R in U[::-1]: a = [c + j for j in cols]; lam[a] = 0; lam[a] = -(R @ lam[c:]) % P
    return lam.T.astype(np.int64), nfree
class V5(Q.K):
    def __init__(s, b, r):
        """b = member on the slice (five variables), l = z0"""
        up = lambda f: {(0,) + m: x for m, x in f.items()}; rn = lambda: int(r.integers(1, P)); lin = lambda d, c: {m: rn() for m in MO[d] if wt(m) == c % 3}; l = Q.Z(0); s.lw, s.sh = 0, b["sh"]; sh = s.sh; h = [None] + [lin(1, sh - W[i]) for i in range(1, 6)]; f = [None] * 7
        for i in range(1, 6): f[i] = Q.plus((1, up(b["f"][i - 1])), (1, Q.mul(l, h[i])))
        f[0] = Q.plus((1, up(b["f"][5])), (1, Q.mul(l, lin(1, sh)))); f[6] = l; q = Q.plus((-1, f[0]), *[(-1, Q.mul(Q.Z(i), h[i])) for i in range(1, 6)]); s.f = f; s.g = [Q.Z(i) for i in range(6)] + [q]
        s.p = [Q.plus((1, up(a)), (1, Q.mul(l, lin(2, 0)))) for a in b["p"]]; s.db = [0] * 6 + [1]; s.sb = [-w for w in W] + [-sh]; s.ga = -sh; s.dt = 0
    def top(s, c=0):
        """the functional on b_i b_j c^3 (coordinates of charge c) that survives: the trace.  returns index and the null space"""
        pr = list(itertools.combinations(range(7), 2)); tr = list(itertools.combinations(range(7), 3)); G = [((i, j), 6 + s.db[i] + s.db[j], s.sb[i] + s.sb[j] + 3 * s.ga) for i, j in pr] + [("a4", 7, 4 * s.ga)]; ix = s.space(G, c)
        src = [(t, 4 + sum(s.db[i] for i in t), sum(s.sb[i] for i in t) + 2 * s.ga) for t in tr]; D = {(i, j, k): [((j, k), s.f[i]), ((i, k), neg(s.f[j])), ((i, j), s.f[k])] for i, j, k in tr}
        sa = [(("a", j), 5 + s.db[j], s.sb[j] + 3 * s.ga) for j in range(7)]; DA = {("a", j): [((min(i, j), max(i, j)), s.g[i] if i < j else neg(s.g[i])) for i in range(7) if i != j] + [("a4", neg(s.f[j]))] for j in range(7)}
        R = s.sparse(G, c, ix, src, D) + s.sparse(G, c, ix, sa, DA); n = len(ix)
        for nme, d, sh in G:
            for p in s.p:
                for m in MO[d - 3]:
                    if (wt(m) + sh - c) % 3 == 0: R.append(([ix[nme, add(k, m)] for k in p], list(p.values())))
        C = np.zeros((len(R), n))
        for i, (a, b) in enumerate(R): np.add.at(C[i], a, b)
        lam, nf = null_random(C, 2); return ix, lam, nf          # two random functionals that vanish on all relations; on closed elements both are multiples of the trace
    def sparse(s, G, c, ix, src, D):
        o = []
        for n, d, sh in src:
            for m in MO[d]:
                if (wt(m) + sh - c) % 3 == 0: o.append(([ix[t, add(k, m)] for t, f in D[n] for k in f], [x for t, f in D[n] for x in f.values()]))
        return o
    def coupling(s, tens, b1, b2, ix, lam):
        """ten x bar x bar -> array (functional, ten, bar1, bar2)"""
        o = np.zeros((len(lam), len(tens), len(b1), len(b2)), np.int64); pr = list(itertools.combinations(range(7), 2))
        for a, x in enumerate(b1):
            u = comp(x)
            for b, y in enumerate(b2):
                v = comp(y)
                for i, j in pr:
                    w = Q.plus((1, Q.mul(u[i], v[j])), (-1, Q.mul(u[j], v[i])))
                    if not w: continue
                    for t, T in enumerate(tens):
                        for k, z in T.items():
                            I = [ix[(i, j), add(k, m)] for m in w]; o[:, t, a, b] = (o[:, t, a, b] + z * (lam[:, I] * np.array(list(w.values())) % P).sum(1)) % P
        return o
neg = lambda f: {k: -v % P for k, v in f.items()}
def comp(x):
    o = [{} for _ in range(7)]
    for ((_, j), m), v in x.items(): o[j][m] = v
    return o
def build(s, w=2, seed=1):
    M = S.setup(w)[0]; r = np.random.default_rng(seed); q = {m: int(r.integers(1, P)) for i, m in enumerate(M) if s >> i & 1}; b = E.member(w, q, r); return q, b, V5(b, r)
def rk(A): A = np.array(A); return F.rank(A.reshape(len(A), -1).copy()) if A.size else 0
def report(s, seed=1, al=2, built=None):
    """al = 2: Q charge al, u 2 al, e 0, dbar - al, L and Hd 0"""
    q, b, v = built or build(s, 2, seed); tens = {}; bars = {c: v.bars(c) for c in range(3)}
    for c in range(3): ix, A, p, fr = v.ten(c); T = list(ix); tens[c] = [{T[i][1]: 1} for i in fr]
    ix, lam, n = v.top(); cQ, cu, ce, cd = al % 3, 2 * al % 3, 0, -al % 3
    udd = v.coupling(tens[cu], bars[cd], bars[cd], ix, lam); QdL = v.coupling(tens[cQ], bars[cd], bars[0], ix, lam); eLL = v.coupling(tens[ce], bars[0], bars[0], ix, lam); u2 = v.coupling(tens[cu], bars[cd], bars[cd][:0], ix, lam)
    allc = np.concatenate([x.reshape(2, -1) for x in (udd, QdL, eLL)], 1)
    return dict(relation=v.ok(), tens=[len(tens[c]) for c in range(3)], fives=[len(v.five(c)[3]) for c in range(3)], bars=[len(bars[c]) for c in range(3)], functional_rank=F.rank(allc.copy()), udd=udd[0].tolist(), QdL=QdL[0].tolist(), eLL=eLL[0].tolist()), v
def summary(r, seed=0):
    """ranks: span of the couplings.  the light Higgs Hd is any direction x of the four doublets;  proton safety needs udd = 0, or QdL = 0 for the three others"""
    g = np.random.default_rng(seed); Qd, e, u = (np.array(r[k], np.int64) for k in ("QdL", "eLL", "udd")); x = g.integers(1, P, 4); return dict(udd=rk(u), down=rk((Qd @ x) % P), lepton=rk((e @ x) % P), QdL_span=rk(Qd.transpose(2, 0, 1)), eLL_span=rk(e.transpose(2, 0, 1)))
if __name__ == "__main__":
    import time
    # exact spectrum: no light five in the channel of the coloured partners (weight 0), one in the Higgs channel (weight 2);  weight 1 is removed by the folding
    import glob
    part, parts = map(int, sys.argv[1:3]); H = "C:/Users/wiljd/AppData/Local/Temp/"; old = {d["support"][0] for f in glob.glob(H + "down_*.json") for d in json.load(open(f))}; L = sorted(x for i in range(5) for x in json.load(open(H + "members_2_%d.json" % i))[1]); pick = [x for x in L if x[3][0] == 0 and x[3][2] == 1]; print("exact", len(pick), flush=True); pick = [x for x in pick if x[0] not in old][part::parts]; out = []; print("to do", len(pick), flush=True)
    for x in pick:
        t0 = time.time(); r, v = report(x[0]); print(x, {k: r[k] for k in ("relation", "tens", "fives", "bars", "functional_rank")}, summary(r), round(time.time() - t0, 1), flush=True); out.append(dict(support=x, **r, summary=summary(r)))
        json.dump(out, open(H + "down_9_%d.json" % part, "w"))

