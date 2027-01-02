"""Pass 13205 E: the mixing of the first two families.  p and q as before, and z2 z4^3 divided by r (or z4^3 z5 multiplied by s).  cells p:q:r:s."""
import sys, json
import numpy as np
import toe_pass13205_fast as Q
def cell(p, q, r, s, n, base=50000, keep=False):
    v = []
    for i in range(n):
        try: v.append(Q.one((1 / r, 1 / p, q, 1, s, q, 1), base + i))
        except (ValueError, IndexError): pass
    v = [x for x in v if x["bars"] == [4, 3]]; md = {k: float(np.median([x[k] for x in v])) for k in list(Q.ME) + ["btau", "Vtb", "colour", "doublet"]}; return dict(p=p, q=q, r=r, s=s, n=len(v), median=md, miss=Q.miss(md), samples=v)
if __name__ == "__main__":
    part, n = int(sys.argv[1]), int(sys.argv[2]); o = []
    for a in sys.argv[3:]: x = cell(*map(float, a.split(":")), n); o.append(x); print(a, x["n"], "miss %.2f" % x["miss"], {k: "%.2g" % y for k, y in x["median"].items()}, flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/three_%d.json" % part, "w"))
