"""Pass 13163c': how much push does a steady flow need, exactly at the border?
Same worlds as 13162_noise, but every unit flowing in direction z gets a bonus m (the push).  Mean flow per link e(m) in an L^3 world.
Expected: weak flow  m = A sqrt(e)  (the 3/2 price);  for the square list the sum over whole numbers obeys  m(e+1) = m(e) + 2t , m(1/2) = t : beyond the first half unit the push is Newton's on average.
usage: flow.py P t L SWEEPS m1 m2 ..."""
import json
import sys

import numpy as np
from numba import njit


@njit(cache=True)
def run(L, p, t, m, sweeps, warm, seed):
    np.random.seed(seed)
    V = L**3
    e = np.zeros((V, 3), np.int64)
    price = np.array([float(k) ** p for k in range(100)])
    head = tail = 0
    tot = 0
    acc = np.zeros(8)
    num = np.zeros(8)
    s1 = L * L
    for s in range(-warm, sweeps):
        b = s * 8 // sweeps if s >= 0 else 0
        for _ in range(3 * V):
            if head == tail:
                head = tail = np.random.randint(V)
            d = np.random.randint(6)
            x, y, z = head // s1, (head // L) % L, head % L
            k = d % 3
            c = 1 if d < 3 else -1
            if k == 0:
                n = ((x + c) % L) * s1 + y * L + z
            elif k == 1:
                n = x * s1 + ((y + c) % L) * L + z
            else:
                n = x * s1 + y * L + (z + c) % L
            j = head if c == 1 else n
            a = e[j, k]
            w = -t * (price[abs(a + c)] - price[abs(a)]) + (m * c if k == 2 else 0.0)
            if w >= 0 or np.random.random() < np.exp(w):
                e[j, k] = a + c
                head = n
                if k == 2:
                    tot += c
            if s >= 0 and head == tail:
                acc[b] += tot / V
                num[b] += 1
    return acc / np.maximum(num, 1)


if __name__ == "__main__":
    p, t, L, n = float(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rows = []
    for m in map(float, sys.argv[5:]):
        r = run(L, p, t, m, n, n // 5, 3)
        rows.append(dict(push=m, flow=float(r.mean()), err=float(r.std() / np.sqrt(8))))
        print({a: round(b, 5) for a, b in rows[-1].items()}, "push/sqrt(flow)", round(m / np.sqrt(max(rows[-1]["flow"], 1e-9)), 3), flush=True)
        json.dump(dict(p=p, t=t, L=L, rows=rows), open(f"../data/toe_pass13163_flow_{p:g}_{L}_{sys.argv[5]}.json", "w"))
