"""Pass 13204 A: proton decay through heavy partners in the two-cubics SU(5) models: fourth order couplings Q Q Q L and u u d e.
 two tens x, y whose product can only meet a coloured five (none is massless) have  x y = d beta(x,y),  beta in B C.   T(x; y, z) = beta(x,y) z - beta(x,z) y  is closed in wedge3 V,  times a bar (b c) -> top group -> one number.
 ambiguity of beta = a massless d-bar: harmless because Q d L = 0 and u d d = 0 in these models."""
import sys, json, itertools
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_cubics as Q
import toe_pass13203_down as D
import toe_pass13203_bicubic as G
import toe_pass13203_members as E
import toe_pass13203_parity as T
def solve(A, b):
    """x with x A = b mod p (rows of A span)"""
    p = F.P; M = np.hstack([A.T % p, (b % p)[:, None]]).astype(np.int64); r = 0; piv = []; n = A.shape[0]
    for c in range(n):
        k = np.nonzero(M[r:, c])[0]
        if not len(k): continue
        k = k[0] + r; M[[r, k]] = M[[k, r]]; M[r] = M[r] * pow(int(M[r, c]), -1, p) % p; z = M[:, c].copy(); z[r] = 0; h = np.nonzero(z)[0]; M[h] = (M[h] - z[h, None] * M[r]) % p; piv.append(c); r += 1
        if r == len(M): break
    if M[r:, n].any(): return None
    x = np.zeros(n, np.int64); x[piv] = M[:r, n]; return x
def setp(p):
    for m in (D, E, T): m.P = p
    G.prime(p)
def beta(v, x, y, c):
    """x, y polynomials of degree two;  x y = sum beta_j f_j mod the cubics.  returns components beta_j"""
    i2 = v.space(v.C2(), c); gens = v.BC(); M, lab = v.image(gens, {("b", j): [("cc", v.f[j])] for j in range(7)}, c, i2); I = v.ideal(v.C2(), c, i2); b = np.zeros(len(i2), np.int64)
    for m, a in Q.mul(x, y).items(): b[i2["cc", m]] = a
    s = solve(np.array(M + I), b)
    if s is None: return None
    o = [{} for _ in range(7)]
    for (n, m), a in zip(lab, s[:len(M)]):
        if a: o[n[1]][m] = int(a)
    return o
def pair(v, U, V, ix, lam):
    o = 0
    for i, j in itertools.combinations(range(7), 2):
        w = Q.plus((1, Q.mul(U[i], V[j])), (-1, Q.mul(U[j], V[i])))
        if w: I = [ix[(i, j), m] for m in w]; o = (o + (lam[0][I] * np.array(list(w.values())) % F.P).sum()) % F.P
    return int(o)
def table(v, X, Y, bars, ix, lam, cxy):
    """T(x; y, z) . bar  for x in X, y < z in Y"""
    B = [[beta(v, x, y, cxy) for y in Y] for x in X]
    if any(b is None for r in B for b in r): return None
    o = np.zeros((len(X), len(Y), len(Y), len(bars)), np.int64); C = [D.comp(b) for b in bars]
    for a in range(len(X)):
        for j, k in itertools.combinations(range(len(Y)), 2):
            t = [Q.plus((1, Q.mul(B[a][j][n], Y[k])), (-1, Q.mul(B[a][k][n], Y[j]))) for n in range(7)]
            for l, c in enumerate(C): o[a, j, k, l] = pair(v, t, c, ix, lam); o[a, k, j, l] = -o[a, j, k, l] % F.P
    return o
def run(s, seed=1, p=32003):
    setp(p); q, b, v = D.build(s, 2, seed); r, _ = D.report(s, seed, built=(q, b, v)); t = {}
    for c in range(3): ix, A, pv, fr = v.ten(c); N = list(ix); t[c] = [{N[i][1]: 1} for i in fr]
    bars = {c: v.bars(c) for c in range(3)}; ix, lam, _ = v.top(); Qd = np.array(r["QdL"], np.int64); W = np.array(F.null(Qd.reshape(-1, 4), 4), np.int64)
    qqq = table(v, t[2], t[2], bars[0], ix, lam, 1); qqql = np.einsum("ijkl,ml->ijkm", qqq, W) % p          # leptons = the three doublets that do not couple to Q d
    ueu = table(v, t[0], t[1], bars[1], ix, lam, 1)           # T(e; u, u') . d
    import toe_pass13203_verify as V
    U = V.up(v); x = next(e for e in np.eye(4, dtype=np.int64) if (Qd @ e % p).any()); dn = Qd @ x % p; eL = np.array(r["eLL"], np.int64); lp = np.einsum("eab,a,mb->em", eL, x, W) % p; nul = lambda A: np.array(F.null(np.array(A, np.int64), np.shape(A)[1]), np.int64).reshape(-1, np.shape(A)[1]); rk = lambda A: int(F.rank(np.array(A).reshape(len(A), -1).copy())) if np.size(A) else 0
    q0 = nul(U.T); qd0 = nul(dn.T); u0 = nul(U); d0 = nul(dn); both = nul(np.vstack([U.T, dn.T])); light = lambda T_, *K: np.einsum(T_, *K) % p
    return dict(support=s, seed=seed, prime=p, QQQL_defined=qqq is not None, QQQL_rank=rk(qqql), QQQHd=rk(np.einsum("ijkl,l->ijk", qqq, x) % p), uude_rank=rk(ueu), massless_Q_up=len(q0), massless_Q_down=len(qd0), massless_Q_both=len(both), QQQL_two_up_massless=rk(light("ijkl,ai->ajkl", qqql, q0)), uude_massless_u=rk(light("eijd,ai->aejd", ueu, u0)), uude_massless_d=rk(light("eijd,ad->aeij", ueu, d0))), dict(qqql=qqql.tolist(), ueu=ueu.tolist(), U=U.tolist(), down=dn.tolist(), lepton=lp.tolist())
if __name__ == "__main__":
    o = []
    for a in sys.argv[1:]: s, sd = map(int, a.split(":")); x, t = run(s, sd); o.append(dict(x, tables=t)); print(x, "\n QQQL", [(i, j, k, l) for i, j, k, l in itertools.product(range(3), repeat=4) if j < k and t["qqql"][i][j][k][l]], "\n ueu", [(e, i, j, d) for e, i, j, d in itertools.product(range(3), repeat=4) if i < j and t["ueu"][e][i][j][d]], flush=True)
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/slow_%s.json" % sys.argv[1].replace(":", "_"), "w"))
