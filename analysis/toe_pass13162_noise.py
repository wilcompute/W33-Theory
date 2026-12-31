"""Pass 13162b: which price lists survive?   Instead of ONE cheapest repair take ALL repairs at once: whole-number flows e on the links of an L^3 world without edges, each counted with weight exp(-t sum |e|^p).
t large = little noise.  For each price list p find the noise at which 'tied' turns into 'free', and measure there and on both sides how the free energy of two opposite messages depends on their distance.
Tool: the worm (Prokofev, Svistunov 2001).   usage: noise.py find P  |  pull P L t  |  size P L t SWEEPS QMAX SEED"""
import json
import sys
import time

import numpy as np
from numba import njit


@njit(cache=True)
def run(L, p, t, sweeps, warm, Q, seed):
    """head walks, tail sits at 0; Q-1 further units flow from 0 to the far place.  returns visits of head, winding^2"""
    np.random.seed(seed)
    V = L * L * L
    e = np.zeros((V, 3), np.int64)
    price = np.array([float(abs(k)) ** p for k in range(200)])
    nb = np.zeros((V, 6), np.int64)
    for x in range(L):
        for y in range(L):
            for z in range(L):
                i = (x * L + y) * L + z
                nb[i, 0] = (((x + 1) % L) * L + y) * L + z
                nb[i, 1] = (x * L + (y + 1) % L) * L + z
                nb[i, 2] = (x * L + y) * L + (z + 1) % L
                nb[i, 3] = (((x - 1) % L) * L + y) * L + z
                nb[i, 4] = (x * L + (y - 1) % L) * L + z
                nb[i, 5] = (x * L + y) * L + (z - 1) % L
    for z in range(L // 2):  # background of Q-1 units along one axis
        e[z, 2] = Q - 1
    hist = np.zeros(V)
    W = np.zeros(3, np.int64)
    w2 = 0.0
    closed = 0
    tail = 0
    head = 0
    for s in range(-warm, sweeps):
        for _ in range(3 * V):
            if head == tail and Q == 1:
                tail = head = np.random.randint(V)
            d = np.random.randint(6)
            n = nb[head, d]
            if d < 3:
                j, k, c = head, d, 1
            else:
                j, k, c = n, d - 3, -1
            a = e[j, k]
            if np.random.random() < np.exp(-t * (price[abs(a + c)] - price[abs(a)])):
                e[j, k] = a + c
                x = (head // (L * L), (head // L) % L, head % L)[k]
                if d < 3 and x == L - 1:
                    W[k] += 1
                if d >= 3 and x == 0:
                    W[k] -= 1
                head = n
            if s >= 0:
                if Q == 1:
                    dx = (head // (L * L) - tail // (L * L)) % L
                    dy = ((head // L) % L - (tail // L) % L) % L
                    dz = (head % L - tail % L) % L
                    hist[(dx * L + dy) * L + dz] += 1
                else:
                    hist[head] += 1
                if head == tail:
                    closed += 1
                    w2 += (W[0] ** 2 + W[1] ** 2 + W[2] ** 2) / 3.0
    return hist, w2 / max(closed, 1)


def green(L):
    k = 2 * np.pi * np.fft.fftfreq(L)
    c = 2 * (3 - np.cos(k)[:, None, None] - np.cos(k)[None, :, None] - np.cos(k)[None, None, :])
    c[0, 0, 0] = 1
    g = 1 / c
    g[0, 0, 0] = 0
    return np.fft.ifftn(g).real


def axis(h, L):
    h = h.reshape(L, L, L)
    return np.array([(h[r, 0, 0] + h[-r, 0, 0] + h[0, r, 0] + h[0, -r, 0] + h[0, 0, r] + h[0, 0, -r]) / 6 for r in range(L // 2 + 1)])


if __name__ == "__main__":
    what, p = sys.argv[1], float(sys.argv[2])
    t0 = time.time()
    if what == "find":  # flow around the world: the same number .516 at the border for all worlds of this kind
        lo, hi = 0.6, 3.0
        L = 12
        for k in range(9):
            t = (lo + hi) / 2
            w = run(L, p, t, 1500, 300, 1, k)[1]
            lo, hi = (t, hi) if w > 0.516 else (lo, t)
        c = (lo + hi) / 2
        ts = c + np.linspace(-0.03, 0.03, 5)
        rows = [(L, float(t), float(run(L, p, t, n, 500, 1, 7)[1])) for L, n in ((12, 12000), (20, 5000)) for t in ts]
        fit = {L: np.polyfit([r[1] for r in rows if r[0] == L], [r[2] for r in rows if r[0] == L], 1) for L in (12, 20)}
        est = {L: float((0.516 - f[1]) / f[0]) for L, f in fit.items()}
        cross = float((fit[20][1] - fit[12][1]) / (fit[12][0] - fit[20][0]))
        out = dict(p=p, rows=rows, border_from_flow=est, crossing=cross, flow_at_crossing=float(np.polyval(fit[20], cross)))
        name = f"find_{p:g}"
    elif what == "pull":
        L, t = int(sys.argv[3]), float(sys.argv[4])
        hs = [axis(run(L, p, t, int(sys.argv[5]), 500, 1, s)[0], L) for s in range(4)]
        F = np.array([-np.log(h / h[0]) for h in hs])
        out = dict(p=p, L=L, t=t, F=F.mean(0).tolist(), err=(F.std(0) / 2).tolist(), green=axis(green(L), L).tolist())
        name = f"pull_{p:g}_{L}_{t:g}"
    elif what == "size":  # at the border: weight of Q units over half the world, for growing worlds
        L, t, n, qm, seed = int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
        r = []
        for Q in range(1, qm + 1):
            h = run(L, p, t, n, 300, Q, 100 * seed + Q)[0]
            r.append(float(axis(h, L)[L // 2] / h[0]) if Q == 1 else float(h[L // 2] / h[0]))
        out = dict(p=p, L=L, t=t, ratios=r)
        name = f"size_{p:g}_{L}_{seed}"
    print(json.dumps(out), round(time.time() - t0))
    json.dump(out, open(f"../data/toe_pass13162_{name}.json", "w"))
