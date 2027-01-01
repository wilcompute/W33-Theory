"""Pass 13195 B: search for exactly three families + one Higgs pair in rank five bundles V'.  l uses coordinates 0,1,2,3 (charge 4 left: no mirror of Q, u, e can appear).
 stage 0: every charge assignment, generic numbers and every single fixed point condition.  stage 1: random zero patterns on the promising ones."""
import itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13195_five as G
F.P = 32003; O = (0, 4, 2, 3); TMP = "C:/Users/wiljd/AppData/Local/Temp/"
def cases():
    for be in itertools.combinations_with_replacement(range(5), 5):
        for ga in itertools.combinations_with_replacement(range(5), 3):
            if (sum(be) + 6 - sum(ga)) % 5 == 0: yield be, ga
def quick(b):
    """None if unsound; else (fives: triplets, doublets, coupled doublets)"""
    if not b.ok or b.ten()[:2] != (0, 16): return None
    t = b.two(2)[0]; d1 = b.low(3); 
    if t[0] or t[1] or d1[0]: return None
    u = b.two(4)[0]; l = b.low(1)
    if u[0] or u[1] or l[0]: return None
    return u[3] + l[1], t[3] + d1[1], t[3]
if __name__ == "__main__":
    part, parts, sec = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]); L = list(cases()); C = [()] + [(c,) for c in itertools.product(range(5), range(3))]; J = [(a, c) for a in L for c in C][part::parts]; r = np.random.default_rng(part); r.shuffle(J := np.array(J, dtype=object)); t0 = time.time(); st = {}; R = []; n = 0
    for (be, ga), c in J:
        if time.time() - t0 > sec: break
        n += 1; b = G.W(be, O, ga, r, c); q = quick(b)
        if q is None: continue
        st[str(q)] = st.get(str(q), 0) + 1
        if q[0] == 0 and q[1] >= 1: R.append(dict(be=be, ga=ga, conds=c, q=q, coker=[b.coker(k) for k in (2, 3, 4)]))
    json.dump(dict(n=n, total=len(J), stat=st, R=R), open(TMP + "ex_%d.json" % part, "w")); print(part, n, len(J), len(R), sorted(st.items(), key=lambda x: -x[1])[:8])
