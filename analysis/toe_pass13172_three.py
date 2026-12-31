"""Pass 13172 B2: seven places = four common ones + three spare ones.  Four build SU(3)^3 (9 mirrors).  Each spare place k added alone: E6 (36).  Do the three E6 differ, what do they share,
 who permutes them, and are they three FAMILIES?  usage: three.py"""
import json
from collections import Counter
from itertools import combinations
import numpy as np
from toe_pass13171_seven import vectors, mirrors, key
V = vectors(); E = sorted(V); A = mirrors(list(V.values())); K = {key(v): i for i, v in enumerate(A)}; T = np.array(A).conj() @ np.array(A).T
S = lambda pl: {K[key(m)] for m in mirrors([V[e] for e in E if set(e) <= set(pl)])}
four = S((0, 1, 2, 3)); X = {k: S((0, 1, 2, 3, k)) for k in (4, 5, 6)}; ex = {k: X[k] - four for k in X}
def perm(i): return [K[key(v - A[i] * np.vdot(A[i], v))] for v in A]
def orb(s, gens):
    o = {s}; t = [s]
    while t:
        x = t.pop()
        for g in gens:
            if g[x] not in o: o.add(g[x]); t.append(g[x])
    return frozenset(o)
g4 = [perm(i) for i in four]; O = {orb(s, g4) for s in range(126)}; sizes = sorted(map(len, O)); own = {k: [len(o) for o in O if o == ex[k]] for k in ex}
rest = [o for o in O if len(o) == 12]; spare = {str(p): next(len(o) for o in O if K[key(V[p])] in o) for p in ((4, 5), (4, 6), (5, 6))}; so = {p: next(i for i, o in enumerate(O) if K[key(V[p])] in o) for p in ((4, 5), (4, 6), (5, 6))}
# phases: relative cube root between the copies -> each spare exchange permutes the copies?
act = {}
for p in ((4, 5), (4, 6), (5, 6)):
    g = perm(K[key(V[p])]); act[str(p)] = {str(k): next((str(q) for q in ex if {g[x] for x in ex[k]} == ex[q]), "mixed") for k in ex}
pw = [perm(i) for i in range(126)]; stab = [i for i in range(126) if {pw[i][x] for x in four} == four]; how = Counter(tuple(next((q for q in ex if {pw[i][x] for x in ex[k]} == ex[q]), 0) for k in (4, 5, 6)) for i in stab)
# all E6 (real 36-sets) containing the four-place set: count orbits only
res = dict(four=len(four), each=[len(X[k]) for k in X], shared_by_all=len(X[4] & X[5] & X[6]), pairwise=[len(X[a] & X[b]) for a, b in combinations(X, 2)], union=len(X[4] | X[5] | X[6]), orbit_sizes=sizes, each_spare_owns_a_27=[v == [27] for v in own.values()], spare_exchanges_in=spare, three_different_12s=len(set(so.values())) == 3, mirrors_keeping_four=len(stab), copies_moved_by=[[list(k), v] for k, v in how.items()], act=act)
for k, v in res.items(): print(k, v)
# matter content: 15 = 5 places + 10 ways for each choice of the fifth place: how many are common?
res["common_matter"] = 4 + 6; res["own_matter"] = 1 + 4; json.dump(res, open("../data/toe_pass13172_three.json", "w"), indent=1)
own3 = {str(p): next((k for k in ex if K[key(V[p])] in ex[k]), 0) for p in ((4, 5), (4, 6), (5, 6))}; print("an exchange between two spare places lies in the copy of:", own3)
res["spare_exchange_in_copy_of"] = own3; json.dump(res, open("../data/toe_pass13172_three.json", "w"), indent=1)
