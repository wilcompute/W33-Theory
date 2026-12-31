"""Pass 13167 B: mirrors as switches.  Each cell of a cubic world carries ten switches (which exchange mirrors act).  One step: with odds eps one
switch flips; otherwise the cell copies a neighbour, odds (number of neighbours with the same set)^2 x (1+s if that set lets atoms be).
Every cell starts with all ten on (E6); hot: eps begins at .95 and falls to its end value; cold: end value from the start.  usage: mirrors.py s eps seeds [cold] [control: same number of favoured sets drawn at random]"""
import json, os, sys
from collections import Counter
from itertools import combinations
import numpy as np
from toe_pass13165_gates import closure
from toe_pass13165_gates import kind
from incidence import pentagram, edges
HERE = os.path.dirname(os.path.abspath(__file__)); R = np.array(pentagram()["doubled_E7_roots"], dtype=np.int64)
ALIVE = ("A2+A1", "A3")


def types():
    f = HERE + "/../data/toe_pass13167_mirror_types.json"
    if os.path.exists(f): return json.load(open(f))
    t = ["none"] + [kind(closure(R[[i for i in range(10) if b >> i & 1]])) for b in range(1, 1024)]
    json.dump(t, open(f, "w")); return t


def run(s, eps, seed, control=False, L=16, steps=500, hot=0.95):
    t = types(); al = np.array([x in ALIVE for x in t]); rng = np.random.default_rng(seed)
    if control: n = al.sum(); al = np.zeros(1024, bool); al[rng.choice(1024, n, replace=False)] = True
    x = np.full((L,) * 3, 1023); par = np.indices((L,) * 3).sum(0) % 2; hist = []
    e1 = eps
    for k in range(steps):
        eps = max(e1, hot + (e1 - hot) * k / (.7 * steps)) if hot else e1
        for q in (0, 1):
            nb = np.stack([np.roll(x, r, a) for a in range(3) for r in (1, -1)]); n = (nb[:, None] == nb[None]).sum(1) * (1 + s * al[nb])
            c = np.cumsum(n, 0); u = rng.random(x.shape) * c[-1]; rep = np.take_along_axis(nb, (c <= u).sum(0)[None], 0)[0]
            x = np.where(par == q, np.where(rng.random(x.shape) < eps, x ^ (1 << rng.integers(0, 10, x.shape)), rep), x)
        if k % 10 == 9: hist.append(float(al[x].mean()))
    c = Counter(x.ravel().tolist()); z, m = c.most_common(1)[0]; T = Counter()
    for a, b in c.items(): T[t[a]] += b / x.size
    first = next((10 * i for i, h in enumerate(hist) if h > .5), None)
    return dict(s=s, eps=e1, hot=hot, seed=seed, control=control, alive=float(np.mean(hist[-15:])), mirrors_on=float(np.mean([bin(v).count("1") for v in x.ravel()])), winner=[edges[i] for i in range(10) if z >> i & 1], winner_type=t[z], share=m / x.size, half_alive_after=first, kinds={k: round(v, 3) for k, v in T.most_common(5)})


if __name__ == "__main__":
    t = types()
    if sys.argv[1] == "table":
        al = [b for b in range(1024) if t[b] in ALIVE]; print(Counter(t[b] for b in al), Counter((t[b], bin(b).count("1")) for b in al))
        for K in ALIVE: print(K, "one flip keeps an atom law:", np.mean([[t[b ^ (1 << i)] in ALIVE for i in range(10)] for b in al if t[b] == K]))
        sys.exit()
    c = "control" in sys.argv; h = 0 if "cold" in sys.argv else .95
    rows = [run(float(s), float(e), int(k), c, hot=h) for s in sys.argv[1].split(",") for e in sys.argv[2].split(",") for k in sys.argv[3].split(",")]
    json.dump(rows, open(HERE + f"/../data/toe_pass13167_mirrors_{'control_' if c else ''}{'cold_' if not h else ''}{sys.argv[1]}_{sys.argv[2]}.json", "w"), indent=1)
    for r in rows: print(r)
