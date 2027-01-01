"""Pass 13200 J: further missing terms inside class N: is there a version in which the first family (down, electron) is massless as well, and can eps and a second small term order the three families?"""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13199_proton as L
import toe_pass13200_class as C
P = H.P
def look(extra, seed=13):
    r = X.build(1, set(C.FIVE) | set(extra), seed)
    if not all(r.c) or r.dims(3) != [3] * 5 or sum(r.dims(7)): return None
    h = H.spectrum(r)["higgs"]
    if h != [0, 1, 0, 0, 1]: return None
    T = {k: v[:, :, 0] for k, v in H.tables(r, 1, 4).items()}; t = [F.rank(v) for v in T.values()]
    if t[1] or not t[0]: return None
    st = C.stable(r); q = L.tensors(r, 1, 4); k = F.null(T["up"], 3); I = np.eye(3, dtype=np.int64); con = lambda a, b, c: F.rank(np.array((np.einsum("ijkn,ai,bj,ck->abcn", *[v.astype(object) for v in (q["QQQ"], a, b, c)]) % P).reshape(-1, q["QQQ"].shape[-1]), np.int64)); return dict(tables=t, stable=st[:2] == (5, 20), QQQ=con(I, I, I), one_heavy=max(con(I, k, k), con(k, I, k)), ueu=F.rank(q["ueu"].reshape(-1, q["ueu"].shape[-1])))
if __name__ == "__main__":
    part = int(sys.argv[1]); T, TQ = X.terms(1); R = [t for t in T if t not in C.FIVE]; o = []
    for k in range(0, 5):
        for c in list(itertools.combinations(R, k))[part::6]:
            x = look(c)
            if x: o.append(dict(extra=list(map(str, c)), small=str(C.SMALL) in map(str, c), **x))
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/fi_%d.json" % part, "w"))
