"""Pass 13196 C: can there be exactly one pair of doublets and no triplet?  generic numbers, every charge assignment, every left out coordinate.
 left r: 4 nothing extra, 0 u pair, 1 e pair, 3 Q pair.  generic numbers give the smallest possible count (semicontinuity), so this decides the recipe with one O(-1)."""
import itertools, json, sys, time
from collections import Counter
import numpy as np
import toe_pass13194_four as F
import toe_pass13195_five as G
import toe_pass13195_exact as E
if __name__ == "__main__":
    F.P = 32003; part, sec = int(sys.argv[1]), float(sys.argv[2]); t0 = time.time(); S = {}; n = 0; H = []
    J = [(r, be, ga) for r in (4, 1, 0, 3) for be in itertools.combinations_with_replacement(range(5), 5) for ga in itertools.combinations_with_replacement(range(5), 3) if (sum(be) - (2 + r) * -1 * 1 * 1 - sum(ga)) % 5 == 0]   # sum of o over the three coordinates that are not 2, r : -(10 - 2 - r) = 2 + r
    for r, be, ga in J[part::6]:
        if time.time() - t0 > sec: break
        n += 1; o = tuple(-c % 5 for c in range(5) if c != r); b = G.W(be, o, ga, np.random.default_rng(part + n)); q = E.quick(b)
        if q is None: continue
        S.setdefault(r, Counter())[str(q[:2])] += 1
        if q[0] == 0 or q[:2] == (1, 1): H.append((r, be, ga, q))
    json.dump(dict(n=n, total=len(J[part::6]), S={k: dict(v) for k, v in S.items()}, H=H), open(E.TMP + "one_%d.json" % part, "w")); print(part, n, len(J[part::6]))
