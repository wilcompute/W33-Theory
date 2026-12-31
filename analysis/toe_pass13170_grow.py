"""Pass 13170 B: tree and law grow together from ONE place.  A place carries: which of the 15 first splits of five its tree has (5 of kind 4+1, 10 of kind 3+2), a big law z (103),
ten switches b.  The first place has a random tree (each kind with chance 1/2), random z, all switches on.  The world fills by copying; meanwhile exchanges (odds of the place's own
tree, only the length noted) change z, switches flip, and with odds g a place gets a new random tree.  All three odds cool.  Copying: two questions (tree with law; switches),
two witnesses until they agree among the filled neighbours, living places believed (1+s) times as easily.   usage: grow.py s seeds [blind : all trees change z like their own exchanges with everything noted]"""
import json, os, sys
from collections import Counter
from itertools import combinations
import numpy as np
from toe_pass13166_rivals import union
from toe_pass13168_erase import fam
from toe_pass13167_mirrors import types, ALIVE, HERE
from incidence import edges
P, w0, tet = union(); K = np.array([sum(1 << i for i in range(10) if P[i, z] == z) for z in range(103)]); al = np.array([t in ALIVE for t in types()])
SPLIT = [frozenset([i]) for i in range(5)] + [frozenset(c) for c in combinations(range(5), 2)]


def tables(noted):
    out = []
    for S in SPLIT:
        lng = np.array([len(S & set(e)) == 1 for e in edges]); w = np.where(lng, 1., 2.); w /= w.sum(); T = np.zeros((103, 103))
        for z in range(103):
            for y in set(P[:, z]): k = P[:, z] == y; T[z, y] = w[k].sum() if noted else sum(np.sqrt(w[k & g]).sum() ** 2 for g in (lng, ~lng))
        out.append(np.cumsum(T / T.sum(1, keepdims=True), 1))
    return np.array(out)


def run(s, seed, L=16, steps=600, noted=False):
    C = tables(noted); r = np.random.default_rng(seed); new = lambda sh: np.where(r.random(sh) < .5, r.integers(0, 5, sh), r.integers(5, 15, sh))
    T = np.full((L,) * 3, -1); z = np.zeros((L,) * 3, int); b = np.full((L,) * 3, 1023); c0 = (L // 2,) * 3; T[c0] = new(1)[0]; z[c0] = r.integers(0, 103); par = np.indices((L,) * 3).sum(0) % 2; full = None; first = int(T[c0])
    for t in range(steps):
        c = min(1, max(0, t / steps - .15) / .65); e, f, g = .9 + (.05 - .9) * c, .9 + (.02 - .9) * c, .1 * (1 - c) + 1e-4
        for q in (0, 1):
            x = T * 103 + z; nx = np.stack([np.roll(x, k, a) for a in range(3) for k in (1, -1)]); nb = np.stack([np.roll(b, k, a) for a in range(3) for k in (1, -1)]); nt = np.stack([np.roll(T, k, a) for a in range(3) for k in (1, -1)]); ok = nt >= 0
            life = ok * (1 + s * al[nb & K[np.where(ok, nx, 0) % 103]])
            def pick(y): n = ((y[:, None] == y[None]) & ok[None]).sum(1) * life; G = np.cumsum(n, 0); return np.take_along_axis(y, (G <= r.random(x.shape) * np.maximum(G[-1], 1e-9)).sum(0).clip(0, 5)[None], 0)[0]
            vx, vb = pick(nx), pick(nb); here = T >= 0; any_ = ok.any(0); act = (par == q) & (here | any_)
            ex = here & (r.random(x.shape) < e); y = (C[np.maximum(T, 0), z] <= r.random(x.shape)[..., None]).sum(-1).clip(0, 102); gx = here & (r.random(x.shape) < g); keep = here & ~any_
            Tn = np.where(ex | keep, T, vx // 103); zn = np.where(ex, y, np.where(keep, z, vx % 103)); Tn = np.where(gx, new(x.shape), Tn); fl = here & (r.random(x.shape) < f); bn = np.where(fl, b ^ (1 << r.integers(0, 10, x.shape)), np.where(keep, b, vb))
            T, z, b = np.where(act, Tn, T), np.where(act, zn, z), np.where(act, bn, b)
        if full is None and (T >= 0).all(): full = t
    c = Counter((T * 103 + z).ravel().tolist()); (k, m), = c.most_common(1); Tt, Z = divmod(k, 103); B = Counter(b.ravel().tolist()).most_common(1)[0][0]
    return dict(s=s, noted=noted, seed=seed, filled_at=full, first_tree="4+1" if first < 5 else "3+2", tree="4+1" if Tt < 5 else "3+2", big_law=fam(Z), tetrahedron=Z in tet, fits=bool(Tt < 5 and Z == tet[Tt]), small_law=types()[B & int(K[Z])], alive=float(al[b & K[z]].mean()), share=m / x.size)


if __name__ == "__main__":
    nt = "noted" in sys.argv; rows = [run(float(sys.argv[1]), int(k), noted=nt) for k in sys.argv[2].split(",")]
    json.dump(rows, open(HERE + f"/../data/toe_pass13170_grow_{sys.argv[1]}_{sys.argv[2].split(',')[0]}{'_noted' if nt else ''}.json", "w"), indent=1)
    for q in rows: print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in q.items() if k not in ("s", "seed")})
