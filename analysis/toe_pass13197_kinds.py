"""Pass 13197 C: all kinds of one-Higgs points.  up to relabelling l = z0 and sh = 0 or 1, Higgs charge 1 or 2.  every root on several random lines: ranks of the four tables, smoothness, fixed point."""
import json, sys
from collections import Counter
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_ring as A
import toe_pass13197_higgs as H
if __name__ == "__main__":
    o = []
    for sh, c in ((0, 1), (0, 2), (1, 1), (1, 2)):
        S = Counter()
        for seed in range(1, int(sys.argv[1]) + 1):
            L = H.Line(0, sh, seed); t, deg, _ = H.roots(L, c + 2 * sh)
            for x in t:
                if not x: continue
                r = L.at(x); s = H.spectrum(r); ok = [sum(r.dims(d)) for d in (7, 8)]; k = []
                for h in (c, -c % 5):
                    for a in range(1, 5):
                        if 2 * a % 5 not in (h, -h % 5): k.append((a, h, tuple(F.rank(v[:, :, 0]) for v in H.tables(r, a, h).values())))
                S[str((s["higgs"], sum(s["family"]), ok, k))] += 1
        o.append(dict(sh=sh, c=c, kinds=dict(S))); print(sh, c, deg); [print("   ", n, k) for k, n in S.items()]
    json.dump(o, open("../data/toe_pass13197_kinds.json", "w"), indent=1)
