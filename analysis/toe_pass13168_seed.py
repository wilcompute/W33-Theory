"""Pass 13168 C: the first living place.  World of toe_pass13167_mirrors (ten switches per place, count-squared copying, living laws copied (1+s) better).
seed : cold world with all ten mirrors on; a ball of radius r carries one living law.  Does it grow?
heat : no ball; the world starts all on, is held at flip rate h and cooled to .05.  How hot must it be?"""
import json, os, sys
import numpy as np
from toe_pass13167_mirrors import types, ALIVE, HERE
al = np.array([t in ALIVE for t in types()]); path = next(b for b in range(1024) if types()[b] == "A2+A1")


def go(x, s, sched, r):
    L = x.shape[0]; par = np.indices(x.shape).sum(0) % 2; h = []
    for eps in sched:
        for q in (0, 1):
            nb = np.stack([np.roll(x, k, a) for a in range(3) for k in (1, -1)]); n = (nb[:, None] == nb[None]).sum(1) * (1 + s * al[nb]); c = np.cumsum(n, 0)
            v = np.take_along_axis(nb, (c <= r.random(x.shape) * c[-1]).sum(0)[None], 0)[0]; x = np.where(par == q, np.where(r.random(x.shape) < eps, x ^ (1 << r.integers(0, 10, x.shape)), v), x)
        a = al[x].mean(); h.append(a)
        if len(h) > 5 and (a == 0 and eps < .02 or a > .8 and eps < .1): break
    return x, h


def seed(s, rad, tries, L=24):
    d = np.sqrt(((np.indices((L,) * 3) - L // 2 + .25) ** 2).sum(0)); w = 0; r = np.random.default_rng(int(100 * s + 10 * rad)); inside = int((d < rad).sum())
    for _ in range(tries): x, h = go(np.where(d < rad, path, 1023), s, [.01] * 250, r); w += h[-1] > .3 or h[-1] > 2 * inside / L**3
    return dict(s=s, places=inside, grew=w, tries=tries)


if __name__ == "__main__":
    if sys.argv[1] == "seed":
        s = float(sys.argv[2]); rows = [seed(s, q, 8) for q in (.6, 1.2, 1.6, 2.1, 2.7, 3.4, 4.5)]; json.dump(rows, open(HERE + f"/../data/toe_pass13168_seed_{s:g}.json", "w"), indent=1, default=float); print(s, [(q["places"], q["grew"]) for q in rows])
    else:
        s = float(sys.argv[2]); rows = []
        for h in map(float, sys.argv[3].split(",")):
            for k in (1, 2, 3):
                r = np.random.default_rng(k); x, a = go(np.full((16,) * 3, 1023), s, [h] * 100 + list(np.linspace(h, .05, 200)) + [.05] * 100, r); rows.append(dict(s=s, heat=h, seed=k, alive=float(a[-1]), mirrors_on=float(np.mean([bin(v).count("1") for v in x.ravel()]))))
        json.dump(rows, open(HERE + f"/../data/toe_pass13168_heat_{s:g}.json", "w"), indent=1, default=float); print("heat", s, [(q["heat"], round(q["alive"], 2), round(q["mirrors_on"], 1)) for q in rows])
