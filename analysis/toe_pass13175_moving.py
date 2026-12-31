"""Pass 13175 E: links AND matter move.  4-d grid, links = phases of Z_3 (the part of the common law that acts as a phase), three families of matter phases t_k(x) in Z_3.
 odds exp( b sum_loops cos F + K sum_k sum_links cos(t_k(x+m) - t_k(x) - U) ).  Each family may be turned as a whole: family phases.
 Order: |mean of exp(i(t_1 - t_2))| over the grid (no force sees it): 0 = family phase kept, >0 = broken by itself.   usage: moving.py b K,K L steps seed start"""
import json, sys
import numpy as np, numba as nb
@nb.njit(cache=True)
def go(U, t, L, b, K, steps, seed, out):
    np.random.seed(seed); n = L ** 4; st = np.array([1, L, L * L, L ** 3]); c = np.array([1., -.5, -.5]); k = 0
    def sh(x, m, d):
        q = (x // st[m]) % L; return x + (((q + d) % L) - q) * st[m]
    for s in range(steps):
        for _ in range(4 * n):
            m = np.random.randint(4); x = np.random.randint(n); w = np.zeros(3); xm = sh(x, m, 1)
            for v in range(3):
                e = 0.
                for a in range(4):
                    if a == m: continue
                    e += b * c[(v + U[a, xm] - U[m, sh(x, a, 1)] - U[a, x]) % 3]; y = sh(x, a, -1); e += b * c[(U[m, y] + U[a, sh(y, m, 1)] - v - U[a, y]) % 3]
                for f in range(3): e += K * c[(t[f, xm] - t[f, x] - v) % 3]
                w[v] = np.exp(e)
            z = np.random.random() * w.sum(); U[m, x] = 0 if z < w[0] else 1 if z < w[0] + w[1] else 2
        for _ in range(3 * n):
            f = np.random.randint(3); x = np.random.randint(n); w = np.zeros(3)
            for v in range(3):
                e = 0.
                for m in range(4): y = sh(x, m, -1); e += K * (c[(t[f, sh(x, m, 1)] - v - U[m, x]) % 3] + c[(v - t[f, y] - U[m, y]) % 3])
                w[v] = np.exp(e)
            z = np.random.random() * w.sum(); t[f, x] = 0 if z < w[0] else 1 if z < w[0] + w[1] else 2
        if s >= steps // 2:
            z3 = np.exp(2j * np.pi / 3 * np.arange(3)); o = 0.
            for f in range(3):
                g = (f + 1) % 3; q = 0j
                for x in range(n): q += z3[(t[f, x] - t[g, x]) % 3]
                o += abs(q) / n / 3
            cl = 0
            for x in range(n):
                for a in range(4):
                    for d in range(a + 1, 4): cl += (U[a, x] + U[d, sh(x, a, 1)] - U[a, sh(x, d, 1)] - U[d, x]) % 3 == 0
            h = 0
            for x in range(n):
                for m in range(4):
                    for f in range(3): h += (t[f, sh(x, m, 1)] - t[f, x] - U[m, x]) % 3 == 0
            out[k] = (o, cl / 6 / n, h / 12 / n); k += 1
    return k
if __name__ == "__main__":
    b, Ks, L, steps, seed, start = float(sys.argv[1]), [float(x) for x in sys.argv[2].split(",")], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    for K in Ks:
        r = np.random.default_rng(seed); n = L ** 4; U, t = (np.zeros((4, n), np.int64), np.zeros((3, n), np.int64)) if start == "cold" else (r.integers(0, 3, (4, n)), r.integers(0, 3, (3, n))); o = np.zeros((steps, 3)); k = go(U, t, L, b, K, steps, seed, o); a = o[:k].mean(0); x = dict(b=b, K=K, L=L, seed=seed, start=start, family_order=float(a[0]), closed=float(a[1]), hop=float(a[2]), noise=float(L ** -2 * .89)); json.dump(x, open(f"../data/toe_pass13175_moving_{b:g}_{K:g}_{L}_{seed}_{start}.json", "w")); print(b, K, L, start, np.round(a, 3))
