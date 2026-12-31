"""Pass 13173 E2: what do the 12s do to matter?  Mirror in a 12 applied to the 81 matter lines: which copy does it land in, does it leave one plane (one SU(3)) alone?
 and: the meetings of three particles, by type (one from each kind / all of one kind), within and between copies."""
import json
from collections import Counter
from itertools import product
import numpy as np
import toe_pass13173_matter as m
from toe_pass13171_seven import key
lab = {l: k for k in m.L for l in m.L[k]}; out = []
for p in range(3):
    R = [i for i in m.rest if np.linalg.norm(m.Pr[p] @ m.A[i]) < 1e-6]; C = Counter(); free = 0
    for i in R:
        for k in m.M:
            for w in m.M[k]:
                v = w - m.A[i] * np.vdot(m.A[i], w); C[(str(k), str(lab.get(key(v), "none")))] += 1; free += np.allclose(v, w)
    out.append(dict(plane=p, mirrors=len(R), moves={"-".join(a): b for a, b in sorted(C.items())}, left_alone=int(free))); print(out[-1])
# do the 12s of one plane + the two SU(3) mirrors close, how do they act on copies as a whole
S = np.array([[out[0]["moves"].get(f"{a}-{b}", 0) for b in (4, 5, 6)] for a in (4, 5, 6)]) / (12 * 27); print("share", S)
typ = lambda w: m.pat(w); T = {}
for tr in [(4, 4, 4), (4, 5, 6)]:
    best = None
    for f in product(range(6), repeat=2):
        x, y, z = m.M[tr[0]], np.exp(1j * np.pi * f[0] / 3) * m.M[tr[1]], np.exp(1j * np.pi * f[1] / 3) * m.M[tr[2]]; h = np.argwhere(np.abs(x[:, None, None] + y[None, :, None] + z[None, None]).max(-1) < 1e-6)
        if best is None or len(h) > len(best): best = h
    T["".join(map(str, tr))] = dict(Counter("same kind" if len({typ(m.M[t][i]) for t, i in zip(tr, q)}) == 1 else "three kinds" for q in best))
print(T); json.dump(dict(moves=out, share=S.tolist(), meetings=T), open("../data/toe_pass13173_mix.json", "w"), indent=1)
