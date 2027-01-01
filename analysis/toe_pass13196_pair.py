"""Pass 13196 E: the kinds with exactly one doublet pair and no triplet, generic and with one or two fixed point conditions: up table, down table, proton rules of both orders."""
import itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13195_five as G
import toe_pass13195_exact as E
import toe_pass13195_judge as J
import toe_pass13195_couple as C
import toe_pass13196_massey as M
K = [(3, (0, 1, 1, 2, 3), (0, 3, 4)), (1, (0, 0, 0, 1, 2), (0, 2, 4)), (0, (0, 0, 0, 1, 3), (0, 2, 4)), (3, (0, 0, 1, 2, 3), (0, 2, 4)), (3, (0, 1, 2, 3, 4), (0, 2, 3)), (3, (0, 0, 2, 3, 4), (2, 3, 4)), (3, (0, 1, 2, 3, 3), (2, 3, 4))]
OO = lambda r: tuple(-c % 5 for c in range(5) if c != r)
if __name__ == "__main__":
    F.P = 32003; part, sec = int(sys.argv[1]), float(sys.argv[2]); t0 = time.time(); S = list(itertools.product(range(5), range(3))); L = [(k, c) for c in [()] + [(s,) for s in S] + list(itertools.combinations(S, 2)) for k in range(len(K))]; o = []
    for n, (k, c) in enumerate(L):
        if n % 6 != part: continue
        if time.time() - t0 > sec: break
        r, be, ga = K[k]; b = G.W(be, OO(r), ga, np.random.default_rng(n), c); q = E.quick(b)
        if q is None or q[0] or q[1] > 2: continue
        ck = [b.coker(j) for j in (3, 4)]
        if ck[0] != ck[1]: continue
        U = C.up(b); up = [F.rank(y) for y in U]
        if c and not any(up): continue
        d = dict(left=r, be=be, ga=ga, conds=c, q=q, up=up, coker=ck[0]); d["down"] = C.down(b)[0]; d["four"] = M.triple(b)[0]; o.append(d); json.dump(o, open(E.TMP + "pa_%d.json" % part, "w"))
    print(part, n, len(L), len(o))
