"""Pass 13205 I: is the charm knob real or only a change of coordinates?  (answer to the audit in the parallel packet 9df6ee8cd.)
 the two z3 terms can be scaled away in F alone.  but space and field are drawn afterwards, so the triple (F, space, field) really changes.  test: follow q = 1 ... 1e6 at p = 1 and p = 30.
 healthy = ratio smallest/largest singular value of the two full rank tests (field everywhere, space smooth) stays away from zero.  if both stay and charm/top -> 0, then charm is massless on a healthy limit and its lightness near the limit does not depend on the ruler."""
import sys, json, itertools
import numpy as np
import toe_pass13205_fast as Q
import toe_pass13204_follow as W
Z = Q.Z
def prep():
    for D_ in (8, 9, 10):
        for m in itertools.product(range(D_ + 1), repeat=5):
            if sum(m) <= D_: m = m + (D_ - sum(m),); Z.MC.setdefault((D_, Z.wt(m)), []).append(m)
def health(w, seed):
    s, r = Q.member(w, seed); q = np.random.default_rng(5); n = lambda f: {k: x / np.sqrt(sum(y * y for y in f.values())) for k, x in f.items()}; p = [n(f) for f in s.p]; g = [[W.d(f, i) for i in range(6)] for f in p]; mn = [Z.plus((1, Z.mul(g[0][i], g[1][j])), (-1, Z.mul(g[0][j], g[1][i]))) for i, j in itertools.combinations(range(6), 2)]
    R = []          # the three eigen lines: resultants
    for k in range(3):
        a = [[f.get(tuple((3 - t) * (i == k) + t * (i == k + 3) for i in range(6)), 0) for t in range(4)] for f in p]; S = np.zeros((6, 6))
        for i in range(3): S[i, i:i + 4] = a[0]; S[i + 3, i:i + 4] = a[1]
        v = np.linalg.svd(S, compute_uv=False); R.append(float(v[-1] / v[0]))
    return dict(field=min(W.full(p + s.f, 5, c, q) for c in range(3)), smooth=W.full(p + mn, 10, 0, q), free=min(R))
if __name__ == "__main__":
    prep(); part = int(sys.argv[1]); o = []
    for p in map(float, sys.argv[2:]):
        for k in (1, 1e2, 1e4, 1e6):
            v = []
            for sd in range(3): w = (1, 1 / p, k, 1, 1, k, 1); h = health(w, 300 + sd); x = Q.one(w, 300 + sd); h.update({a: x[a] for a in ("ct", "sb", "mutau", "colour", "bars")}); v.append(h)
            m = {a: float(np.median([x[a] for x in v])) for a in v[0] if a != "bars"}; o.append(dict(p=p, q=k, median=m, rows=v)); print("p %g q %g" % (p, k), {a: "%.1e" % x for a, x in m.items()}, [x["bars"] for x in v], flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/health_%d.json" % part, "w"))
