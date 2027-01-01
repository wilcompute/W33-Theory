"""Pass 13201 K: physical sizes in the charm class with the fitted metrics of pass 13199.  q4 = factor on the x4^5 coefficient of the space (first try, fails: the shapes compensate).  e = factor on the two field terms of toe_pass13201_pair2.py, which control charm / top."""
import json, sys
import numpy as np
import toe_pass13198_num as N
import toe_pass13200_class as C
import toe_pass13200_slope as Z
from toe_pass13201_shape import Z3
PAIR2 = [("A", (2, 4), (0, 0, 1, 1, 0)), ("A", (3, 4), (0, 0, 2, 0, 0))]
def model(seed, e, q4=1.):
    c, q = Z.coefs(seed)
    for t in Z3: c[t] = 0
    for t in PAIR2: c[t] *= e
    q[(0, 0, 0, 0, 5)] *= q4; c[C.SMALL] = c.get(C.SMALL, 0); return [N.Poly(g) for g in ({m: v for m, v in f.items() if v} for f in C.cub(c))], N.Poly({**q, (5, 0, 0, 0, 0): 1.}), c
if __name__ == "__main__":
    C.model = model; part, n = int(sys.argv[1]), int(sys.argv[2]); o = []
    for i in range(n):
        for q4 in (.004, 1.):
            try: r = json.loads(json.dumps(C.one(200 + 10 * part + i, q4), default=float)); r["e"] = q4
            except Exception as e: r = dict(seed=200 + 10 * part + i, e=q4, error=repr(e)[:200])
            o.append(r); print({k: (np.round(v, 4).tolist() if isinstance(v, list) else v) for k, v in r.items()}, flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/ke_%d.json" % part, "w"))
