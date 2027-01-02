"""Pass 13204 L: follow ONE member to the far end of the knob, same dice.  three health numbers, each a ratio smallest/largest singular value of a table that must have full rank:
 smooth (two cubics and the minors of their gradients in degree ten), field (f_0..f_6 and cubics in degree five), and the lowest masses: smallest nonzero singular values of the closedness table of the fives (small = a pair about to become massless)."""
import sys, json, itertools
import numpy as np
import toe_pass13204_size as Z
from toe_pass13204_charm import FIX, OPT
def d(f, i):
    o = {}
    for m, x in f.items():
        if m[i]: k = list(m); k[i] -= 1; o[tuple(k)] = x * m[i]
    return o
def full(gens, D, c, r):
    M = Z.MC.get((D, c)) or [m for m in Z.itertools.product(range(D + 1), repeat=6) if sum(m) == D and Z.wt(m) == c]; ix = {m: i for i, m in enumerate(M)}; n = len(M); C = np.zeros((n + 40, n)); w = np.array([Z.nr(m) for m in M]); B = []
    def put(B, C): return C + r.normal(size=(n + 40, len(B))) @ np.array(B)
    for g in gens:
        e = sum(next(iter(g))); k = Z.wt(next(iter(g))); no = np.sqrt(sum(x * x for x in g.values()))
        for m in Z.MC[D - e, (c - k) % 3]:
            v = np.zeros(n)
            for a, x in g.items(): v[ix[Z.add(a, m)]] += x / no
            B.append(v * w)
            if len(B) == 400: C = put(B, C); B = []
    if B: C = put(B, C)
    s = np.linalg.svd(C, compute_uv=False); return float(s[n - 1] / s[0])
def mass(s, c):
    G = s.BC; ix = s.sp(G, c); i2 = s.sp([("cc", 4, 2 * s.ga)], c); w = np.array([Z.nr(m) for _, m in ix]); w2 = np.array([Z.nr(m) for _, m in i2]); I = np.array(s.rel([("cc", 4, 2 * s.ga)], c, i2, [], {})) * w2; A = np.zeros((len(ix), len(i2)))
    for (j, m), i in ix.items():
        for k, a in s.f[j].items(): A[i, i2["cc", Z.add(k, m)]] += a
    A = A * w2 / w[:, None] if False else (A * w2); B = Z.rowspace(I); A = A - A @ B.T @ B; x = np.linalg.svd(A, compute_uv=False); x = x[x > 1e-13 * x[0]]; return (x[-4:] / x[0]).tolist(), len(x)
def run(kc, kp, seed, heavy=True):
    r = np.random.default_rng(seed); w = (1 / kc, 1 / kp, 1 / kc, 1, 1, 1, 1); F = {m: r.normal() * k for m, k in zip(FIX + OPT, w)}; s = Z.M(F, r); o = dict(kc=kc, kp=kp, seed=seed, err=float(s.err)); q = np.random.default_rng(5)
    o["field"] = [full(s.p + s.f, 5, c, q) for c in range(3)]; o["low"] = [mass(s, c) for c in range(3)]
    if heavy: g = [[d(f, i) for i in range(6)] for f in s.p]; mn = [Z.plus((1, Z.mul(g[0][i], g[1][j])), (-1, Z.mul(g[0][j], g[1][i]))) for i, j in itertools.combinations(range(6), 2)]; o["smooth"] = [full(s.p + mn, 10, 0, q)]
    return o
if __name__ == "__main__":
    for D_ in (8, 9, 10):
        for m in itertools.product(range(D_ + 1), repeat=5):
            if sum(m) <= D_: m = m + (D_ - sum(m),); Z.MC.setdefault((D_, Z.wt(m)), []).append(m)
    sd = int(sys.argv[1]); o = []
    for a in sys.argv[2:]: kc, kp = map(float, a.split(":")); x = run(kc, kp, sd); o.append(x); print(kc, kp, "field", ["%.1e" % v for v in x["field"]], "smooth", ["%.1e" % v for v in x["smooth"]], "low", [(["%.1e" % v for v in l], n) for l, n in x["low"]], flush=True); json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/follow_%d_%s.json" % (sd, sys.argv[2].replace(":", "_")), "w"))
