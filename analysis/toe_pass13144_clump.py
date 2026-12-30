"""Pass 13144d: clumps of gaps.  Least discomfort found for k missing texts close together (beam search over exact single removals), against k gaps
far apart.  Also: how alike the clump is to a compact ball (texts that are uneasy)."""
import json
import sys

import numpy as np
from toe_pass13140_cell import torus
from toe_pass13140_defect import World, f
from toe_pass13143_expand import deaths, part

if __name__ == "__main__":
    pat, width, most = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    T, X, A = torus(pat, 5)
    k = len(X) // 125
    base = frozenset(T)
    W = World(T, 0)
    P = part(W)
    near = {}
    beam, res = [(0, frozenset(), frozenset(), frozenset())], [[0, 0]]

    def go(s, back=False):
        a, b = (s[1], s[2]) if not back else (s[2], s[1])
        for t in a:
            W.sub(t)
        for t in b:
            W.add(t)

    for step in range(1, most + 1):
        new = {}
        for s in beam:
            go(s)
            Q = part(W)
            bad = {v for e, x in W.e.items() if f(len(x)) for v in e} | s[3]
            cand = [v for v in (bad | {u for v in bad & set(Q) for u in Q[v]}) if v in Q] if s[3] else [v + k * 62 for v in range(k)]
            for v in cand:
                for c, w, st, nw in deaths(W, v, Q):
                    out = set(s[1]) | {t for t in st if t in base}
                    inn = (set(s[2]) - set(st)) | set(nw)
                    both = out & inn
                    new.setdefault((s[0] + c, hash(frozenset(inn - both))), (s[0] + c, frozenset(out - both), frozenset(inn - both), s[3] | {w}))
            go(s, True)
        q = sorted(new.values(), key=lambda x: x[0])
        beam = q[:width]
        res.append([step, int(beam[0][0])])
        print(pat, "gaps", step, "least discomfort", beam[0][0], "per gap", round(beam[0][0] / step, 2), "states", len(new), flush=True)
        json.dump(dict(pattern=pat, width=width, least=res), open(f"../data/toe_pass13144_clump_{pat}.json", "w"), indent=1)
