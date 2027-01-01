"""Pass 13200 E: the third class (shift 1, h 3, a 2, five zeros).  symmetry behind its zeros; which heavy states open the two leftover couplings; several independent choices of numbers."""
import ast, itertools, json
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13199_symm as S
import toe_pass13200_parity as A
ZERO = {("A", (1, 2), (0, 0, 0, 0, 2)), ("A", (1, 3), (0, 0, 0, 1, 1)), ("A", (2, 4), (0, 1, 0, 0, 1)), ("A", (3, 4), (0, 1, 0, 1, 0)), ("c", (0, 0, 0, 1, 2))}
def heavy(V):
    """complement of the kernel"""
    K = V; o = []; 
    for e in np.eye(3, dtype=np.int64):
        if F.rank(np.r_[K, [e]]) > len(K): o.append(e); K = np.r_[K, [e]]
    return np.array(o)
def opened(r, a, h):
    """rank for each choice light/heavy of the three slots"""
    s = A.M(r); q, B, K, t = A.basis(r, s, a, h); T = {k: v[:, :, 0] for k, v in H.tables(r, a, h).items()}; KK = dict(Q=F.null(np.c_[T["up"], T["down"]].T, 3), u=F.null(T["up"], 3), d=F.null(T["down"], 3), L=F.null(np.c_[T["lepton"], T["neutrino"]].T, 3), e=F.null(T["lepton"], 3)); pol = lambda k, V: [{m: int(c) for m, c in zip([next(iter(b)) for b in B[k]], v) if c} for v in V]; HV = {k: pol(k, heavy(v)) for k, v in KK.items()}; o = {}
    for nm, (x, y, z, same) in A.OPS.items():
        for pat in itertools.product("lh", repeat=3):
            S_ = [K[k] if p == "l" else HV[k] for k, p in zip((x, y, z), pat)]; v, bad = A.triple(s, q, x, y, z, *S_, False); o[nm + " " + "".join(pat)] = (A.rk(v), bad)
    return t, o
if __name__ == "__main__":
    T, TQ = S.allt(); out = {}
    for nm, Z, a, h in (("paired", A.PAIR, 2, 2), ("third", ZERO, 2, 3)):
        rest = [t for t in T + TQ if t not in Z]; ex = S.explained(rest, sorted(Z, key=str)); L = []
        for sd in (21, 22, 23):
            r = X.build(1, Z, sd); assert r.dims(3) == [3] * 5 and not sum(r.dims(7)); t, o = opened(r, a, h); x = A.study(r, a, h); L.append(dict(tables=t, higgs=H.spectrum(r)["higgs"], opened={k: v for k, v in o.items() if v[0] or v[1]}, **{k: x[k] for k in A.OPS}))
        out[nm] = dict(zeros=sorted(map(str, Z)), explained_by_symmetry=ex, runs=L); print(nm, ex, [(l["tables"], l["higgs"]) for l in L]); print({k: (v["all"], v["light"]) for k, v in L[0].items() if k in A.OPS}); [print("  ", k, v) for k, v in L[0]["opened"].items()]; print(all(l == L[0] for l in L))
    print("group", S.hnf([S.rel(t) for t in T + TQ if t not in ZERO]))
    json.dump(json.loads(json.dumps(out, default=str)), open("../data/toe_pass13200_third.json", "w"), indent=1)
