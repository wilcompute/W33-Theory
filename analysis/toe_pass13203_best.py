"""Pass 13203 K: the best member in detail.  F = z2^3 z5 + z1 z4^2 z5 + z3^2 z4^2 (support 10248): which quarks are in the one dangerous coupling u d d?  two primes, several random members."""
import json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13203_bicubic as G
import toe_pass13203_down as D
import toe_pass13203_members as E
def one(s, p, seed):
    for m in (D, E): m.P = p
    G.prime(p); q, b, v = D.build(s, 2, seed); r, _ = D.report(s, seed, built=(q, b, v)); t = {}
    for c in (1, 2): ix, A, pv, fr = v.ten(c); T = list(ix); t[c] = [T[i][1] for i in fr]
    # up table Q (charge 2) x u (charge 1): value of the surviving functional of degree four
    ix, A, pv, fr = v.five(0); lam = np.zeros(len(ix), np.int64); lam[fr[0]] = 1
    for row, j in zip(A, pv): lam[j] = -row[fr[0]] % p
    T = {k[1]: i for k, i in ix.items()}; U = np.array([[lam[T[F.add(a, c)]] for c in t[1]] for a in t[2]], np.int64) % p; udd = np.array(r["udd"], np.int64); Qd = np.array(r["QdL"], np.int64); flat = Qd.transpose(0, 1, 2).reshape(-1, 4); h = flat[np.nonzero(flat.any(1))[0][0]]; x = h; down = Qd @ x % p
    u0 = np.array(F.null(U, 3), np.int64); d0 = np.array(F.null(down, 3), np.int64); light_u = np.einsum("xu,uab->xab", u0, udd) % p; ll = np.einsum("xab,ca,db->xcd", light_u, d0, d0) % p; anyu = np.einsum("uab,ca,db->ucd", udd, d0, d0) % p
    heavyQ = np.array(F.null(U.T.copy(), 3), np.int64); mix = int(F.rank((heavyQ @ down) % p)) if len(heavyQ) else None
    return dict(prime=p, seed=seed, summary=D.summary(r), up_rank=int(F.rank(U.copy())), massless_u=len(u0), massless_d=len(d0), massless_u_in_udd=bool(light_u.any()), udd_on_two_massless_d=bool(anyu.any()), massless_u_and_two_massless_d=bool(ll.any()), bottom_row_on_massless_Q=mix, Vtb_zero=bool(mix and F.rank(np.hstack([U, down]).copy()) == int(F.rank(U.copy())) + 1 and not ((U.T @ down) % p).any()))
if __name__ == "__main__":
    o = [one(int(sys.argv[1]), p, sd) for p, sd in ((32003, 1), (10007, 2))]
    for x in o: print(sys.argv[1], x, flush=True)
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/best_%s.json" % sys.argv[1], "w"))
