"""Pass 13203 C: three families of SU(5) on two cubics folded by three, with a heavy top.
 V = cohomology of O(-1) -> O^6 + O(1) -> O(2).  pass 13197 demanded  sum z_i f_i + q l = 0.  it is enough that the sum vanishes ON the space: here the sum IS the first cubic p1.
 Higgs first: a quartic F in the five slice variables (l = 0), F = three orbits of fourth powers; the six quadrics f_i kill F, p1 = sum z_i f_i + l (...) kills F by itself, p2 is any cubic that kills F."""
import sys, json, itertools
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_cubics as Q
P, MO, W, wt, add = Q.P, Q.MO, Q.W, Q.wt, Q.add
def pw(a, m):
    o = 1
    for x, k in zip(a, m): o = o * pow(int(x), k, P) % P
    return o
def prime(p):
    global P
    P = Q.P = F.P = p
def quartic(seed, lw=0, n=400000):
    """a quartic that is NOT a sum of nine fourth powers: choose the killers of charge 1 and 2 freely (linear conditions), then hit the last block (corank two) by sampling.  needs a small prime"""
    r = np.random.default_rng(seed); w = W[lw]; sl = lambda d, c: [m for m in MO[d] if m[lw] == 0 and wt(m) == c % 3]; M4 = sl(4, w); ix = {m: i for i, m in enumerate(M4)}; k0 = 2 * w % 3; R = []       # self paired block: 2 k = w
    for k in range(3):
        if k == k0: continue
        for _ in range(2):
            f = {m: int(r.integers(0, P)) for m in sl(2, k)}
            for n_ in sl(2, w - k):
                v = np.zeros(len(M4), np.int64)
                for m, x in f.items(): v[ix[add(m, n_)]] = x
                R.append(v)
    K = np.array(F.null(np.array(R), len(M4))); B = sl(2, k0); J = np.array([[ix[add(a, b)] for b in B] for a in B])
    for _ in range(20):
        v = r.integers(0, P, (n, len(K))) @ K % P; D = v[:, J]; g = np.nonzero(np.round(np.linalg.det(D.astype(float))).astype(np.int64) % P == 0)[0]
        for i in g:
            if F.rank(D[i].copy()) == 3:
                q = {m: int(x) for m, x in zip(M4, v[i])}; c = [F.rank(np.array([[q[add(a, b)] for b in sl(2, w - k)] for a in sl(2, k)])) for k in range(3)]
                if c == [3, 3, 3]: return q, len(K)
    return None, len(K)
class T(Q.K):
    def __init__(s, seed=0, lw=0, orbits=3, points=None, quartic=None):
        F.P = P; r = np.random.default_rng(seed); rn = lambda: int(r.integers(1, P)); s.lw, s.sh, s.seed = lw, 0, seed; s.X = X = [i for i in range(6) if i != lw]; s.w = W[lw]
        A = points if points is not None else [[0 if i == lw else rn() for i in range(6)] for _ in range(orbits)]; s.pts = A
        sl = lambda d, c: [m for m in MO[d] if m[lw] == 0 and wt(m) == c % 3]; val = (lambda m: sum(pw(a, m) for a in A) % P) if quartic is None else (lambda m: quartic.get(m, 0))
        def kill(d, c): M, D = sl(d, c), sl(4 - d, s.w - c); return [{m: int(x) for m, x in zip(M, v) if x % P} for v in F.null(np.array([[val(add(m, n)) for m in M] for n in D], np.int64), len(M))]
        mix = lambda B: Q.plus(*[(rn(), b) for b in B]); lin = lambda d, c: {m: rn() for m in MO[d] if wt(m) == c % 3}; l = Q.Z(lw); s.kills = [len(kill(2, c)) for c in range(3)]
        f = [Q.plus((1, mix(kill(2, -W[i]))), (1, Q.mul(l, lin(1, -W[i] - s.w)))) for i in range(6)] + [l]; g = [Q.Z(i) for i in range(6)] + [lin(2, -s.w)]; s.f, s.g = f, g
        s.p = [Q.plus(*[(1, Q.mul(a, b)) for a, b in zip(f, g)]), Q.plus((1, mix(kill(3, 0))), (1, Q.mul(l, lin(2, -s.w))))]
        s.db = [0] * 6 + [1]; s.sb = [-w for w in W] + [W[lw]]; s.ga = 0; s.dt = W[lw] % 3
def smooth(b, p):
    """singular points of p1 = p2 = 0 over the field with p elements, and points of the space on l = 0 where the recipe breaks"""
    V = []
    for k in range(6): V.append(np.array(list(itertools.product(range(p), repeat=5 - k)), np.int64).reshape(p ** (5 - k), 5 - k)); V[-1] = np.hstack([np.zeros((len(V[-1]), k), np.int64), np.ones((len(V[-1]), 1), np.int64), V[-1]])
    Z = np.vstack(V); pws = [np.ones_like(Z)]
    for _ in range(3): pws.append(pws[-1] * Z % p)
    def ev(f, d=None):
        o = np.zeros(len(Z), np.int64)
        for m, x in f.items():
            m = list(m)
            if d is not None:
                x = x * m[d]; m[d] -= 1
                if m[d] < 0: continue
            t = np.full(len(Z), x % p)
            for j, e in enumerate(m): t = t * pws[e][:, j] % p
            o += t
        return o % p
    on = (ev(b.p[0]) == 0) & (ev(b.p[1]) == 0); Z = Z[on]; pws = [q[on] for q in pws]; J = [[ev(q, d) for d in range(6)] for q in b.p]; r2 = np.zeros(len(Z), bool)
    for i, j in itertools.combinations(range(6), 2): r2 |= (J[0][i] * J[1][j] - J[0][j] * J[1][i]) % p != 0
    tear = np.ones(len(Z), bool)
    for f in b.f: tear &= ev(f) == 0
    return dict(points=len(Z), singular=int((~r2).sum()), torn=int(tear.sum()))
if __name__ == "__main__":
    for p in (31, 43):
        prime(p)
        for seed in range(1, 5):
            q, n = quartic(seed)
            if q is None: print("no quartic", p, seed, n); continue
            b = T(seed, 0, quartic=q); print(p, seed, "space", n, "kill", b.kills, "tens", [len(b.ten(c)[3]) for c in range(3)], "fives", [len(b.five(c)[3]) for c in range(3)], "bars", [len(b.bars(c)) for c in range(3)], flush=True)

