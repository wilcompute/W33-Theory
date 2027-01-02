"""Pass 13205 D: two knobs.  p: the term z2^2 z5^2 divided by p (orders leptons and down quarks).  q: the two terms with z3 multiplied by q (orders charm).  also f: z2 z5^3 and z5^4 kept or also enlarged.
 output per cell: medians, miss of the medians, colour partner relative to equal strengths, share of single members with miss below 0.5 and colour above 1/10 of usual."""
import sys, json
import numpy as np
import toe_pass13205_fast as Q
if __name__ == "__main__":
    part, parts, n = map(int, sys.argv[1:4]); G = [(p, q) for q in (1, 10, 30, 100) for p in (1, 10, 30, 100, 300, 1000)][part::parts]; o = []
    for p, q in G:
        v = []
        for i in range(n):
            try: v.append(Q.one((1, 1 / p, q, 1, 1, q, 1), 50000 + i))
            except (ValueError, IndexError): pass
        v = [x for x in v if x["bars"] == [4, 3]]; md = {k: float(np.median([x[k] for x in v])) for k in list(Q.ME) + ["btau", "Vtb", "colour", "doublet"]}; o.append(dict(p=p, q=q, n=len(v), median=md, miss=Q.miss(md), samples=v)); print(p, q, len(v), "miss %.2f" % o[-1]["miss"], {k: "%.2g" % x for k, x in md.items()}, flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/two_%d.json" % part, "w"))
