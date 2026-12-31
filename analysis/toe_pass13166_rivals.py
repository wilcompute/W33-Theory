"""Pass 13166 A2: all three families of large laws in one world: 40 of SU(3)^3, 36 of SU(6)xSU(2), 27 of SO(10).
Same step as law.py.  usage: rivals.py eps seeds [odds]"""
import json, os, sys
import numpy as np
from toe_pass13165_gates import closure
from clock import labels
from incidence import pentagram
import toe_pass13166_law as m
HERE = m.HERE


def union():
    S, P, w, tet = m.laws(); R = np.array(pentagram()["doubled_E7_roots"], dtype=np.int64); P27, _ = labels()
    A = closure(R); pos = [tuple(r) for r in A if next(x for x in r if x) > 0]; ix = {r: i for i, r in enumerate(pos)}
    P36 = [[ix.get(tuple(t), ix.get(tuple(-t))) for t in (np.array(v) - (np.array(v) @ r // 4) * r for v in pos)] for r in R]
    return np.hstack([P, np.array(P36) + 40, np.array(P27) + 76]), w, tet


def run(L, eps, seed, which="theirs", steps=400, cool=None):
    P, w, tet = union(); w = m.odds(which, w); n = P.shape[1]; rng = np.random.default_rng(seed); cw = np.cumsum(w); par = np.indices((L,) * 3).sum(0) % 2
    fam = rng.integers(0, 3, (L,) * 3); x = np.where(fam == 0, rng.integers(0, 40, fam.shape), np.where(fam == 1, 40 + rng.integers(0, 36, fam.shape), 76 + rng.integers(0, 27, fam.shape)))
    e0 = eps
    for t in range(steps):
        if cool: eps = e0 + (cool - e0) * min(1, t / (.8 * steps))
        for q in (0, 1):
            nb = np.stack([np.roll(x, s, a) for a in range(3) for s in (1, -1)])
            cnt = (nb[:, None] == nb[None]).sum(1) + .5 * (nb == x) + 1e-3 * rng.random(nb.shape); own = (nb == x).sum(0) + .5
            rep = np.where(own >= cnt.max(0) - 1e-2, x, np.take_along_axis(nb, cnt.argmax(0)[None], 0)[0])
            g = np.minimum(np.searchsorted(cw, rng.random(x.shape)), 9); x = np.where(par == q, np.where(rng.random(x.shape) < eps, P[g, x], rep), x)
    c = np.bincount(x.ravel(), minlength=n); z = int(c.argmax()); mu = np.array([(w * (P[:, k] != k)).sum() for k in range(n)])
    return dict(odds=which, eps=e0, seed=seed, winner=z, family="SU(3)^3" if z < 40 else "SU(6)xSU(2)" if z < 76 else "SO(10)", tetrahedron=z in tet, share=float(c.max() / x.size), mutation=float(mu[z]),
                family_shares=[float(c[:40].sum() / x.size), float(c[40:76].sum() / x.size), float(c[76:].sum() / x.size)], lowest=[[float(mu[a:b].min()), int((mu[a:b] < mu[a:b].min() + 1e-9).sum())] for a, b in ((0, 40), (40, 76), (76, 103))])


if __name__ == "__main__":
    o = sys.argv[3] if len(sys.argv) > 3 else "theirs"
    rows = [run(20, float(e), int(s), o) for e in sys.argv[1].split(",") for s in sys.argv[2].split(",")]
    json.dump(rows, open(HERE + f"/../data/toe_pass13166_rivals_{o}_{sys.argv[1].replace(',', '-')}_{sys.argv[2].replace(',', '-')}.json", "w"), indent=1)
    print(rows[0]["lowest"])
    for r in rows: print(r["odds"], r["eps"], r["seed"], r["winner"], r["family"], r["tetrahedron"], round(r["share"], 3), r["mutation"], [round(v, 3) for v in r["family_shares"]])
