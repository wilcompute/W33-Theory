"""Pass 13096: does the most symmetric Tian-Yau point produce a mass hierarchy?  p1 = sum x^3, p2 = sum y^3, p3 = bilinear, swap-symmetric."""
import json, os, itertools
import numpy as np
import toe_pass13095_swap as T
P = T.P
def main():
    W = T.poly({tuple(x): int(max(x) == 3) for x in T.comps(3, 4)}); basis = {}
    for ch in range(3):
        B, R = T.ideal(W, 1, ch); A, piv = T.rref(T.dense(B, R)); basis[ch] = [B[i] for i in range(len(B)) if i not in piv]
    B, R = T.ideal(W, 3, 0); phi, n = T.functional(T.dense(B, R)); assert [len(basis[c]) for c in range(3)] + [n] == [9, 7, 7, 1], ([len(basis[c]) for c in range(3)], n)
    assert all(sum(v * int(phi[c]) for c, v in r) % P == 0 for r in R)
    ix = {m: i for i, m in enumerate(B)}; f = lambda a, b, c: int(phi[ix[T.add(T.add(a, b), c)]]); L, Q = basis[0], basis[1]; Qc = [T.swap(q) for q in Q]
    K = np.array([[[f(l, a, b) for b in Qc] for a in Q] for l in L]); H = np.array([[[f(l, a, b) for b in L] for a in L] for l in L])
    out = dict(lam=["".join(map(str, l)) for l in L], rank_D=[T.rank(K[c]) for c in range(9)], entries_D=[int((K[c] != 0).sum()) for c in range(9)], rank_H=[T.rank(H[c]) for c in range(9)])
    r = np.random.default_rng(3); tot = lambda s: T.rank(sum(int(r.integers(1, P)) * K[c] for c in s) % P)
    out["max_rank_by_number_of_vevs"] = [max(tot(s) for s in itertools.combinations(range(9), n)) for n in range(1, 10)]; out["rank_all"] = tot(range(9)); print(out)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "toe_pass13096_fermat.json"), "w"), indent=1)
if __name__ == "__main__": main()
