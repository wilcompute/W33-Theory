"""Pass 13201 L: a geometric reason for the missing terms?  the parallel vacuum_selection_20270101/matter found that in the paired class all five cubics vanish together at a fat point on a coordinate axis.
 here: the common zeros of the five cubics in the slice P3 (x0 = 0), counted on each axis with multiplicity (local length, mod p, power series up to a cut) for every class, and for random patterns with the same spectrum."""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13198_texture as X
import toe_pass13199_proton as L
import toe_pass13200_class as C
from toe_pass13201_shape import Z3
P = F.P
def local(r, ax, N=9):
    """dimension of k[y1,y2,y3] / (cubics at x_ax = 1, x_0 = 0) modulo total degree >= N; stable in N means finite length"""
    v = [i for i in range(1, 5) if i != ax]; mo = [m for m in itertools.product(range(N), repeat=3) if sum(m) < N]; ix = {m: i for i, m in enumerate(mo)}; R = []
    for f in r.c:
        g = {}
        for m, c in f.items():
            if m[0] == 0: k = tuple(m[i] for i in v); g[k] = (g.get(k, 0) + c) % P
        if g.get((0, 0, 0), 0): return 0
        for s in mo:
            w = np.zeros(len(mo), np.int64)
            for m, c in g.items():
                t = tuple(a + b for a, b in zip(m, s))
                if t in ix: w[ix[t]] = (w[ix[t]] + c) % P
            if w.any(): R.append(w)
    return len(mo) - F.rank(np.array(R)) if R else len(mo)
def axes(zeros, seed=31):
    r = X.build(1, set(zeros), seed); return [local(r, a, 7) for a in range(1, 5)], [local(r, a, 8) for a in range(1, 5)]
if __name__ == "__main__":
    o = {}
    for nm, z in (("generic", []), ("paired", L.PAIR), ("N", C.FIVE), ("N special", C.FIVE + [C.SMALL]), ("charm", Z3), *((("charm minus %d" % i), [t for j, t in enumerate(Z3) if j != i]) for i in range(3))): o[nm] = axes(z); print(nm, o[nm], flush=True)
    json.dump(o, open("data/toe_pass13201_base.json", "w"), indent=1)
