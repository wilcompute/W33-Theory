"""Pass 13195 D: exact spectrum (no triplet, no mirror of Q u e) AND an up quark coupling: random zero patterns and pairs of fixed point conditions over all 882 charge assignments."""
import itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13195_five as G
import toe_pass13195_exact as E
import toe_pass13195_couple as C
if __name__ == "__main__":
    F.P = 101; part, sec = int(sys.argv[1]), float(sys.argv[2]); r = np.random.default_rng(700 + part); L = list(E.cases()); S = list(itertools.product(range(5), range(3))); t0 = time.time(); R = []; n = hit = 0; w8 = np.ones(len(L))
    while time.time() - t0 < sec:
        k = r.choice(len(L), p=w8 / w8.sum()); be, ga = L[k]; conds = tuple(S[i] for i in r.choice(15, r.integers(0, 4), replace=False)); pz = tuple(r.choice([0, 0, .1, .25, .4], 3)); seed = int(r.integers(1 << 30)); b = G.W(be, E.O, ga, np.random.default_rng(seed), conds, pz); n += 1
        if not b.ok: continue
        l = b.low(1)
        if l[0] or l[1]: continue                                          # forced triplet
        if b.ten()[:2] != (0, 16): continue
        u = b.two(4)[0]
        if u[3] or u[0] or u[1]: continue
        t = b.two(2)[0]; d = b.low(3)
        if t[0] or t[1] or d[0] or not t[3]: continue
        ck = [b.coker(j) for j in (3, 4)]
        if ck[0] != ck[1]: continue
        hit += 1; w8[k] = min(w8[k] + 4, 40); U = C.up(b); rk = [F.rank(y) for y in U]
        if max(rk) > 0: R.append(dict(be=be, ga=ga, conds=conds, pz=pz, seed=seed, up=rk, doub=t[3] + d[1], coker=ck[0]))
    json.dump(dict(n=n, hit=hit, R=R), open(E.TMP + "top_%d.json" % part, "w"), default=int); print(part, n, hit, len(R))
