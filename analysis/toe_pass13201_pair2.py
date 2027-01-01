"""Pass 13201 N: pairs of kept coefficients of the field (not of the space) that lower charm / top in the charm class.  exact limit: both absent, ranks mod p; and the scaling with both of size e."""
import itertools, json
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13200_slope as Z
import toe_pass13201_shape as S
def ranks(z):
    r = X.build(1, set(z), 31)
    if not all(r.c) or r.dims(3) != [3] * 5 or sum(r.dims(7)): return None
    s = H.spectrum(r)["higgs"]
    if s[4] != 1: return None
    return [F.rank(v[:, :, 0]) for v in (lambda t: [t[k] for k in S.NM])(H.tables(r, 1, 4))], s
if __name__ == "__main__":
    K = [t for t in Z.TT if t not in S.Z3]; o = []
    for k in (1, 2, 3):
        for z in itertools.combinations(K, k):
            x = ranks(S.Z3 + list(z))
            if not x or x[0][0] != 1 or any(set(map(tuple, y["zs"])) <= set((str(t),) for t in z) for y in o): continue
            v = {e: [S.tab(s, mod={t: e for t in z}) for s in range(20, 30)] for e in (.1, .01)}; m = {e: np.median([[T["up"][1] / T["up"][0], T["down"][0] / T["up"][0], T["neutrino"][0] / T["up"][0]] for T in v[e] if T], axis=0) for e in v}
            o.append(dict(zs=[(str(t),) for t in z], ranks=x[0], higgs=x[1], e1=m[.1].tolist(), e2=m[.01].tolist())); print([str(t) for t in z], x, "charm/top %.1e %.1e" % (m[.1][0], m[.01][0]), "b/t %.2f nu/t %.2f" % tuple(m[.01][1:]), flush=True)
    json.dump(o, open("../data/toe_pass13201_pair2.json", "w"), indent=1); print(len(o))
