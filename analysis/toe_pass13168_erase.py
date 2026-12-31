"""Pass 13168 A: one principle for keeping AND choosing a law?  On its way to a neighbour a law z meets one of ten exchanges (odds w = 1/8 short, 1/16 long).
Exchanges that end in the same law are different ways to the same end.  What is recorded decides what adds:
 all    : which exchange happened is known  -> odds add                     (Pass 13166)
 length : only short or long is known       -> amplitudes add within a length
 none   : nothing is known                  -> all amplitudes add
Odds of the end laws are divided by their sum.  Then the 103-law contest (40 SU(3)^3, 36 SU(6)xSU(2), 27 SO(10)) with count-squared repair.
usage: erase.py record eps seeds"""
import json, os, sys
from collections import Counter
import numpy as np
import toe_pass13166_law as m
from toe_pass13166_rivals import union
HERE = m.HERE


def table(rec):
    P, w, tet = union(); n = P.shape[1]; sh = w > .1; T = np.zeros((n, n))
    for z in range(n):
        for y in set(P[:, z]):
            k = P[:, z] == y
            T[z, y] = w[k].sum() if rec == "all" else sum(np.sqrt(w[k & g]).sum() ** 2 for g in (sh, ~sh)) if rec == "length" else np.sqrt(w[k]).sum() ** 2
    return T / T.sum(1, keepdims=True), tet


def fam(z): return "SU(3)^3" if z < 40 else "SU(6)xSU(2)" if z < 76 else "SO(10)"


def run(rec, eps, seed, L=20, steps=300, cool=None):
    e0 = eps
    T, tet = table(rec); n = len(T); C = np.cumsum(T, 1); r = np.random.default_rng(seed); par = np.indices((L,) * 3).sum(0) % 2; f = r.integers(0, 3, (L,) * 3)
    x = np.where(f == 0, r.integers(0, 40, f.shape), np.where(f == 1, 40 + r.integers(0, 36, f.shape), 76 + r.integers(0, 27, f.shape)))
    for t in range(steps):
        if cool is not None: eps = e0 + (cool - e0) * min(1, max(0, t / steps - .4) / .5)
        for q in (0, 1):
            nb = np.stack([np.roll(x, s, a) for a in range(3) for s in (1, -1)]); k = (nb[:, None] == nb[None]).sum(1).astype(float)
            c = np.cumsum(k, 0); v = np.take_along_axis(nb, (c <= r.random(x.shape) * c[-1]).sum(0)[None], 0)[0]
            y = (C[x] <= r.random(x.shape)[..., None]).sum(-1).clip(0, n - 1); x = np.where(par == q, np.where(r.random(x.shape) < eps, y, v), x)
    c = np.bincount(x.ravel(), minlength=n); z = int(c.argmax())
    return dict(record=rec, eps=e0, cooled_to=cool, seed=seed, winner=z, family=fam(z), tetrahedron=z in tet, share=float(c.max() / x.size), change=float(1 - T[z, z]))


if __name__ == "__main__":
    if sys.argv[1] == "table":
        out = {}
        for rec in ("all", "length", "none"):
            T, tet = table(rec); mu = 1 - np.diag(T); out[rec] = {fam(a): dict(lowest=float(mu[a:b].min()), how_many=int((mu[a:b] < mu[a:b].min() + 1e-9).sum())) for a, b in ((0, 40), (40, 76), (76, 103))}; print(rec, out[rec])
        json.dump(out, open(HERE + "/../data/toe_pass13168_erase_table.json", "w"), indent=1); sys.exit()
    cl = float(sys.argv[4]) if len(sys.argv) > 4 else None
    rows = [run(sys.argv[1], float(e), int(s), cool=cl) for e in sys.argv[2].split(",") for s in sys.argv[3].split(",")]
    json.dump(rows, open(HERE + f"/../data/toe_pass13168_erase_{sys.argv[1]}_{sys.argv[2]}_{sys.argv[3].split(chr(44))[0]}{'_cool' if cl is not None else ''}.json", "w"), indent=1)
    print(sys.argv[1], Counter((r["eps"], r["family"], r["tetrahedron"]) for r in rows))
