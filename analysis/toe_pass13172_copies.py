"""Pass 13172 B: three families in the 126 mirrors?  Orbits of W(E6) (five places) on the 126 mirrors of seven places; and how E6's 36 repeat under the cube-root phases."""
import json
from collections import Counter
import numpy as np
from toe_pass13171_seven import vectors, mirrors, key
V = vectors(); E = sorted(V); A = mirrors(list(V.values())); K = {key(v): i for i, v in enumerate(A)}
def orbits(gen):
    p = [[K[key(v - m * np.vdot(m, v))] for v in A] for m in gen]; seen = set(); out = []
    for s in range(len(A)):
        if s in seen: continue
        o = {s}; t = [s]
        while t:
            x = t.pop()
            for q in p:
                if q[x] not in o: o.add(q[x]); t.append(q[x])
        seen |= o; out.append(sorted(o))
    return out
five = [V[e] for e in E if max(e) < 5]; O = orbits(five); res = dict(orbits=[len(o) for o in O]); print(res)
in36 = {K[key(m)] for m in mirrors(five)}; T = np.array(A).conj() @ np.array(A).T; ref = np.array(five)
info = []
for o in O:
    v = A[o[0]]; g = abs(np.array([np.vdot(A[i], v) for i in in36])); info.append(dict(size=len(o), is_E6=set(o) == in36, products_with_E6={str(k): c for k, c in Counter(np.round(g, 2)).items()}))
print(info)
four = [V[e] for e in E if max(e) < 4]; res["orbits_four"] = sorted(len(o) for o in orbits(four)); print("four places:", res["orbits_four"])
# is each 45-orbit a real copy of something? rank and reality
for o in O:
    B = np.array([A[i] for i in o]); t = (B.conj() @ B.T)[:50, :50]; tri = abs(np.einsum("ab,bc,ca->abc", t, t, t).imag).max(); print(len(o), "largest imaginary triple", round(float(tri), 3), Counter(np.round(abs(t[0]), 2)))
res["info"] = info; json.dump(res, open("../data/toe_pass13172_copies.json", "w"), indent=1)
