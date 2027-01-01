"""Pass 13196 F: the main case S checked: several seeds, two primes, stability, spectrum, all couplings of third and fourth order; single special conditions: does any give a down quark or lepton table?"""
import itertools, json, sys, time
import numpy as np
import toe_pass13194_four as F
import toe_pass13195_five as G
import toe_pass13195_exact as E
import toe_pass13195_couple as C
import toe_pass13195_final as T
import toe_pass13195_judge as J
import toe_pass13196_massey as M
if __name__ == "__main__":
    what = sys.argv[1]; o = []
    if what == "check":
        F.P = int(sys.argv[2])
        for s in map(int, sys.argv[3].split(",")): b = T.make("S", s); q = b.spec(); o.append(dict(p=F.P, seed=s, relation=b.check(), stable=T.stable(b), table=T.table(b), spec=q, coker=[b.coker(k) for k in (2, 3, 4)], third=J.judge(b), fourth=M.triple(b)[0])); print(o[-1], flush=True)
        json.dump(o, open(E.TMP + "ms_%d_%s.json" % (F.P, sys.argv[3][0]), "w"))
    else:
        F.P = 32003; part = int(sys.argv[2]); t0 = time.time()
        for n, c in enumerate(itertools.product(range(5), range(3))):
            if n % 3 != part: continue
            b = G.W((0, 0, 0, 1, 3), (4, 3, 2, 1), (0, 2, 4), np.random.default_rng(n), (c,)); q = E.quick(b)
            if q is None or q[0]: o.append(dict(cond=c, q=q)); continue
            o.append(dict(cond=c, q=q, coker=[b.coker(k) for k in (3, 4)], up=[F.rank(y) for y in C.up(b)], down=C.down(b)[0])); json.dump(o, open(E.TMP + "mc_%d.json" % part, "w"))
        print(o)
