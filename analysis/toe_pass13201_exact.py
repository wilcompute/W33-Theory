"""Pass 13201 I: exact checks (mod p, three random members) of the charm class, and the search for a symmetry behind its three missing terms.
 J: neutrino numbers.  one neutrino coupling y, one right handed neutrino N whose partner has the value w.  N mixes with the B-L force partner (mass m) through g w.  integrating both out: m_nu = (y v)^2 m / (g w)^2 for g w >> m is the double seesaw; for g w << m the pair N, force partner gives M_N = (g w)^2 / m and m_nu = (y v)^2 m / (g w)^2 again."""
import itertools, json
import numpy as np
import toe_pass13194_four as F
import toe_pass13197_higgs as H
import toe_pass13198_texture as X
import toe_pass13199_proton as L
import toe_pass13199_symm as S
import toe_pass13200_class as C
import toe_pass13200_parity as A
from toe_pass13201_shape import Z3
P = H.P
def exact(seed, zeros=Z3, a=1, h=4):
    r = X.build(1, set(zeros), seed); x = A.study(r, a, h); T = {k: v[:, :, 0] for k, v in H.tables(r, a, h).items()}; q = L.tensors(r, a, h)["QQQ"]; I = np.eye(3, dtype=np.int64); ku = F.null(T["up"], 3); kq = F.null(np.c_[T["up"], T["down"]].T, 3); con = lambda a, b, c: F.rank(np.array((np.einsum("ijkn,ai,bj,ck->abcn", *[v.astype(object) for v in (q, a, b, c)]) % P).reshape(-1, q.shape[-1]), np.int64)) if min(len(a), len(b), len(c)) else 0
    return dict(seed=seed, smooth=not sum(r.dims(7)), families=r.dims(3), higgs=H.spectrum(r)["higgs"], stable=C.stable(r)[:2], tables=x["tables"], couplings={k: [x[k]["all"], x[k]["light"]] for k in A.OPS}, light_Q=len(kq), QQQL_by_heavy=dict(none=con(kq, kq, kq), one=max(con(I, kq, kq), con(kq, I, kq)), two=max(con(I, I, kq), con(I, kq, I)), three=con(I, I, I)))
def mnu(y, w, m, g=.7, v=174.):
    """light masses of (nu, N, force partner) in GeV"""
    return np.sort(abs(np.linalg.eigvalsh(np.array([[0, y * v, 0], [y * v, 0, g * w], [0, g * w, m]]))))
if __name__ == "__main__":
    o = dict(exact=[exact(s) for s in (31, 32, 33)]); [print(x) for x in o["exact"]]; T_, TQ = S.allt(); o["symmetry_explains"] = {str(k): [bool(b) for b in S.explained([t for t in T_ + TQ if t not in k], list(k))] for n in (1, 2, 3) for k in itertools.combinations(Z3, n)}; print(o["symmetry_explains"])
    o["neutrino"] = []
    for y in (.8 * .005, .8 * .005 * .07, 1e-5):
        for m in (1e3, 1e5, 1e7):
            w = (y * 174) * (m / 5e-11) ** .5 / .7; o["neutrino"].append(dict(y=y, m=m, w_for_005_eV=w, check=float(mnu(y, w, m)[0]))); print("y %.1e  m %.0e  w %.1e GeV" % (y, m, w))
    json.dump(o, open("../data/toe_pass13201_exact.json", "w"), indent=1, default=str)
