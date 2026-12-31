"""Pass 13169 E: everything in one world.  A place carries a big law z (one of 103) and ten switches b.  Step: with odds e (exchange, only the length noted) z changes as in
toe_pass13168_erase; with odds f one switch flips; otherwise it asks two witnesses until they agree on (z,b); living pairs are believed (1+s) times as easily.
Living: the mirrors that are on AND keep z build colour+weak (A2+A1) or A3.  Start: all at random, all switches on; e from .98 to .05, f from .95 to .02.
usage: world.py s record seeds [apart]"""
import json, os, sys
from collections import Counter
import numpy as np
import toe_pass13168_erase as er
from toe_pass13166_rivals import union
from toe_pass13167_mirrors import types, ALIVE, HERE
from incidence import edges
P, w0, tet = union(); K = np.array([sum(1 << i for i in range(10) if P[i, z] == z) for z in range(103)]); al = np.array([t in ALIVE for t in types()])


def run(s, rec, seed, L=16, steps=500, apart=False):
    T, _ = er.table(rec); C = np.cumsum(T, 1); r = np.random.default_rng(seed); z = r.integers(0, 103, (L,) * 3); b = np.full((L,) * 3, 1023); par = np.indices((L,) * 3).sum(0) % 2
    for t in range(steps):
        c = min(1, max(0, t / steps - .15) / .65); e = .98 + (.05 - .98) * c; f = .95 + (.02 - .95) * c
        for q in (0, 1):
            x = z * 1024 + b; nb = np.stack([np.roll(x, k, a) for a in range(3) for k in (1, -1)]); n = (nb[:, None] == nb[None]).sum(1) * (1 + s * al[(nb % 1024) & K[nb // 1024]])
            g = np.cumsum(n, 0); v = np.take_along_axis(nb, (g <= r.random(x.shape) * g[-1]).sum(0)[None], 0)[0]; zn, bn = v // 1024, v % 1024
            if apart:                                          # two questions: first the big law, then the switches
                a_ = 1 + s * al[(nb % 1024) & K[nb // 1024]]; pk = lambda y: (lambda g: np.take_along_axis(y, (g <= r.random(x.shape) * g[-1]).sum(0)[None], 0)[0])(np.cumsum((y[:, None] == y[None]).sum(1) * a_, 0)); zn, bn = pk(nb // 1024), pk(nb % 1024)
            y = (C[z] <= r.random(x.shape)[..., None]).sum(-1).clip(0, 102); ex = r.random(x.shape) < e; fl = r.random(x.shape) < f
            zn = np.where(ex, y, np.where(fl & (not apart), z, zn)); bn = np.where(fl, b ^ (1 << r.integers(0, 10, x.shape)), np.where(ex & (not apart), b, bn)); z = np.where(par == q, zn, z); b = np.where(par == q, bn, b)
    x = Counter((z * 1024 + b).ravel().tolist()); (k, m), = x.most_common(1); Z, B = divmod(k, 1024); on = B & int(K[Z])
    return dict(s=s, record=rec, apart=apart, seed=seed, big_law=er.fam(Z), tetrahedron=Z in tet, small_law=types()[on], alive=float(al[b & K[z]].mean()), share=m / z.size, big_share=float((z == Z).mean()), mirrors=[edges[i] for i in range(10) if on >> i & 1])


if __name__ == "__main__":
    s, rec = float(sys.argv[1]), sys.argv[2]; ap = 'apart' in sys.argv; rows = [run(s, rec, int(k), apart=ap) for k in sys.argv[3].split(",")]
    json.dump(rows, open(HERE + f"/../data/toe_pass13169_world_{s:g}_{rec}_{sys.argv[3].split(',')[0]}{'_apart' if ap else ''}.json", "w"), indent=1)
    for q in rows: print({k: (round(v, 2) if isinstance(v, float) else v) for k, v in q.items() if k != "seed"})
