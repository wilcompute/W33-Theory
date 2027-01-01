"""Pass 13200 C: inside the paired class, switch off further terms and ask for QQQL = 0 as soon as two of the three Q are massless (then the proton sees it only through two small mixings)."""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13199_proton as L
import toe_pass13200_parity as A
def test(drop, seed=11):
    r = X.build(1, set(A.PAIR) | set(drop), seed)
    if not all(r.c) or r.dims(3) != [3] * 5 or sum(r.dims(7)): return None
    h = H.spectrum(r)["higgs"]
    if h != [0, 0, 1, 1, 0]: return None
    T = H.tables(r, 2, 2); t = [F.rank(v[:, :, 0]) for v in T.values()]; x = L.light(r, 2, 2); return dict(tables=t, joint=F.rank(np.c_[T["up"][:, :, 0], T["down"][:, :, 0]]), **x)
if __name__ == "__main__":
    part, parts, kmax = map(int, sys.argv[1:4]); T, TQ = X.terms(1); R = [t for t in T if t not in A.PAIR]; J = [c for k in range(0, kmax + 1) for c in itertools.combinations(R, k)][part::parts]; o = []
    for d in J:
        x = test(d)
        if x: o.append(dict(drop=list(map(str, d)), **x))
    json.dump(dict(tried=len(J), ok=o), open("C:/Users/wiljd/AppData/Local/Temp/tw_%d.json" % part, "w"))
