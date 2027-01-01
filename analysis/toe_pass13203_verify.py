"""Pass 13203 M: the best members again: other random numbers, other primes, with the parity test."""
import sys, json
import numpy as np
import toe_pass13194_four as F
import toe_pass13203_bicubic as G
import toe_pass13203_down as D
import toe_pass13203_members as E
import toe_pass13203_parity as T
def one(s, p, seed):
    for m in (D, E, T): m.P = p
    G.prime(p); b = D.build(s, 2, seed); r, _ = D.report(s, seed, built=b); return dict(support=s, prime=p, seed=seed, tens=r["tens"], fives=r["fives"], bars=r["bars"], functional_rank=r["functional_rank"], down=D.summary(r)["down"], up=int(F.rank(up(b[2]).copy())), **T.test(r))
def up(v):
    t = {}
    for c in (1, 2): ix, A, pv, fr = v.ten(c); T_ = list(ix); t[c] = [T_[i][1] for i in fr]
    ix, A, pv, fr = v.five(0); lam = np.zeros(len(ix), np.int64); lam[fr[0]] = 1
    for row, j in zip(A, pv): lam[j] = -row[fr[0]] % F.P
    X = {k[1]: i for k, i in ix.items()}; return np.array([[lam[X[F.add(a, c)]] for c in t[1]] for a in t[2]], np.int64) % F.P
if __name__ == "__main__":
    s = int(sys.argv[1]); o = []
    for a in sys.argv[2:]: p, sd = map(int, a.split(":")); o.append(one(s, p, sd)); print(o[-1], flush=True)
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/verify_%d_%s.json" % (s, sys.argv[2].replace(":", "_")), "w"))
