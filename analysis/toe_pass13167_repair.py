"""Pass 13167 C: where does repair come from?  A cell hears its six neighbours.  If nothing records WHO handed the law down, the hands
that bring the same law add as amplitudes: odds = (number)^2.  If a record is kept they add as odds: number.  g = part without record:
weight(n) = (1-g) n + g n^2.  usage: repair.py g eps seed start"""
import json, os, sys
import numpy as np
import toe_pass13166_law as m
HERE = m.HERE


def run(g, eps, seed, start, L=20, steps=400):
    S, P, w, tet = m.laws(); T0 = json.load(open(HERE + "/../data/toe_pass13166_law_table.json"))["most_faithful"][0]
    rng = np.random.default_rng(seed); cw = np.cumsum(w); par = np.indices((L,) * 3).sum(0) % 2
    x = rng.integers(0, 40, (L,) * 3) if start == "random" else np.full((L,) * 3, T0); tr = []
    for t in range(steps):
        for q in (0, 1):
            nb = np.stack([np.roll(x, s, a) for a in range(3) for s in (1, -1)])
            n = (nb[:, None] == nb[None]).sum(1).astype(float)
            c = np.cumsum((1 - g) + g * n, 0); u = rng.random(x.shape) * c[-1]      # each hand counts weight(n)/n
            rep = np.take_along_axis(nb, (c < u).sum(0)[None], 0)[0]
            k = np.minimum(np.searchsorted(cw, rng.random(x.shape)), 9)
            x = np.where(par == q, np.where(rng.random(x.shape) < eps, P[k, x], rep), x)
        if t >= steps // 2: c0 = np.bincount(x.ravel(), minlength=40); tr.append((c0.max() / x.size, c0.argmax()))
    z = int(tr[-1][1])
    return dict(g=g, eps=eps, seed=seed, start=start, share=float(np.mean([a for a, _ in tr])), winner=z, faithful=z == T0, tetrahedron=z in tet)


if __name__ == "__main__":
    gs, es, ss = [[float(v) for v in a.split(",")] for a in sys.argv[1:4]]; st = sys.argv[4]
    rows = [run(g, e, int(s), st) for g in gs for e in es for s in ss]
    json.dump(rows, open(HERE + f"/../data/toe_pass13167_repair_{st}_{sys.argv[1].replace(',', '-')}.json", "w"), indent=1)
    for r in rows: print(r)
