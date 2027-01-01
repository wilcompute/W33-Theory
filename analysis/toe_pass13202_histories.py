"""Pass 13202 H: blank memory with a law that treats all cells alike.  the parallel history_law_20270101 showed that one single history cannot carry the full symmetry, but a law over histories can.
 here: at each tick the particle writes its bit on one of M cells.  'ring': cells in turn (one history, breaks the symmetry of the cells).  'symmetric': the cell is drawn at random, the same law for every cell; every single history is still exactly reversible.
 recorded over 600 ticks: best return chance of the mean over histories, of single histories, and the entropy of the particle."""
import json, sys
import numpy as np
import toe_pass13200_arrow as A
def walk(M, cells):
    D = 2 ** M; v = np.zeros((120, 4, D), np.float32); s = A.IX[(0, 1, 2, 3, 4)]; v[s, 0, 0] = 1; idx = np.arange(D); f, h = [], []; Cm = A.C.astype(np.float32)
    for j in cells:
        u = np.einsum("ab,pbd->pad", Cm, v); w = np.zeros_like(u)
        for a in range(4): x = u[A.T[:, a], a]; w[:, a] = x[:, idx ^ ((a & 1) << int(j))] if M else x
        v = w; f.append(float(v[s, 0, 0]) ** 2); r = np.einsum("pad,pbd->ab", v, v); e = np.linalg.eigvalsh(r); e = e[e > 1e-9]; h.append(float(-(e * np.log2(e)).sum()))
    return np.array(f), np.array(h), float(abs((v ** 2).sum() - 1))
if __name__ == "__main__":
    part = int(sys.argv[1]); n = 600; o = []
    for M, k in {0: ((1, 24), (2, 24)), 1: ((3, 24), (4, 24)), 2: ((5, 20), (6, 16)), 3: ((7, 12),), 4: ((8, 8),)}[part]:
        g = np.random.default_rng(100 + M); ring = walk(M, [t % M for t in range(n)]); z = [walk(M, g.integers(0, M, n)) for _ in range(k)]; F = np.array([x[0] for x in z]); H = np.array([x[1] for x in z])
        o.append(dict(M=M, histories=k, ring=float(ring[0][1:].max()), ring_entropy_min=float(ring[1][20:].min()), mean_best=float(F.mean(0)[1:].max()), mean_best_after_20=float(F.mean(0)[20:].max()), single_best=np.percentile(F[:, 1:].max(1), [0, 50, 100]).tolist(), single_best_after_20=np.percentile(F[:, 20:].max(1), [0, 50, 100]).tolist(), entropy_min=float(H.mean(0)[20:].min()), ring_best_after_20=float(ring[0][20:].max()), norm=max(x[2] for x in z))); print({a: (np.round(b, 4).tolist() if not isinstance(b, int) else b) for a, b in o[-1].items()}, flush=True)
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/hs_%d.json" % part, "w"))
