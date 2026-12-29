"""Pass 13137a: hide the floor from TWO kinds of records.  Floor = grid of cells, two copying directions (rows, columns).
Order of two records in one row or column:
 weak   : later copied = later (13133; counts ~ s + sqrt(p) T, the T is the floor's own time, cf. Life L455)
 strict : not ordered (counts ~ s - sqrt(p) T)
 lots   : every record draws two lots, one compared within its row, one within its column; Poisson number per cell
Claim: with lots the order is exactly that of a random (Poisson) scatter, so NO count of any kind sees the floor.
Longest chains at equal area n*m (equal own time) and different speed, at two rates; floor time read from the two rates;
and twins (same start, same end): their difference is blind to the T-term under every rule."""
import json
from bisect import bisect_left, bisect_right

import numpy as np


def longest(y, strict):
    a = []
    for v in y:
        k = bisect_left(a, v) if strict else bisect_right(a, v)
        if k == len(a):
            a.append(v)
        else:
            a[k] = v
    return len(a)


def chain(n, m, p, rule, r):
    if rule == "lots":
        k = r.poisson(p, (n, m))
        i, j = np.nonzero(k)
        i, j = np.repeat(i, k[i, j]), np.repeat(j, k[i, j])
        x, y = i + r.random(len(i)), j + r.random(len(j))
        return longest(y[np.argsort(x)], True), len(x)
    i, j = np.nonzero(r.random((n, m)) < p)
    o = np.lexsort((j if rule == "weak" else -j, i))
    return longest(j[o], rule == "strict"), len(i)


if __name__ == "__main__":
    r = np.random.default_rng(37)
    P, out = (0.04, 0.36), []
    shapes = [(128, 128), (64, 256), (32, 512), (16, 1024)]
    for rule in ("weak", "strict", "lots"):
        for n, m in shapes:
            L = np.array([[chain(n, m, p, rule, r)[0] for p in P] for _ in range(150)]) / np.sqrt(P)
            T, s, v = n + m, 2 * np.sqrt(n * m), (m - n) / (m + n)
            q = np.sqrt(P)
            z = (L[:, 1] - L[:, 0]) / (q[1] - q[0])
            out.append(dict(rule=rule, n=n, m=m, speed=v, T=T, s=s, scaled=L.mean(0).tolist(), err=(L.std(0) / np.sqrt(len(L))).tolist(), floor_time=float(z.mean()), floor_err=float(z.std() / np.sqrt(len(z)))))
            print(rule, "speed %.2f" % v, "T", T, "own time", s, "scaled chains", np.round(L.mean(0), 1), "+-", np.round(L.std(0) / 12.2, 1), "floor time read", round(z.mean(), 1), "+-", round(z.std() / 12.2, 1), flush=True)
    tw = []
    for rule in ("weak", "strict", "lots"):
        for a, b in ((96, 32), (112, 16)):  # traveller goes (a,b) then (b,a); the one at home (128,128)
            d = np.array([[chain(128, 128, p, rule, r)[0] - chain(a, b, p, rule, r)[0] - chain(b, a, p, rule, r)[0] for p in P] for _ in range(300)])
            e = d.mean(0) / np.sqrt(P)
            tw.append(dict(rule=rule, leg=[a, b], own_time_lost=256 - 4 * np.sqrt(a * b), scaled=e.tolist(), err=(d.std(0) / np.sqrt(len(d) * np.array(P))).tolist()))
            print("twins", rule, a, b, "own time lost %.1f" % tw[-1]["own_time_lost"], "scaled count lost", np.round(e, 1), "+-", np.round(tw[-1]["err"], 1), flush=True)
    json.dump(dict(chains=out, twins=tw), open("../data/toe_pass13137_lots.json", "w"), indent=1)
