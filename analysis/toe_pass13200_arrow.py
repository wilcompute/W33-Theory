"""Pass 13200 H: blank memory and the arrow of time.  closed puzzle world of the parallel moving_blank_20270101/memory.py (one blank, four tiles, one four way particle), plus a ring of M blank bits.
 each tick: scatter, swap blank and tile, write one bit of the chosen way on the bit under the head (xor), turn the ring by one.  one fixed reversible law.  M = 0 is the original world.
 recorded: entropy of the particle, chance to be back at the start, entropy dips after the start up."""
import itertools, json, sys
import numpy as np
PS = list(itertools.permutations(range(5))); IX = {p: i for i, p in enumerate(PS)}; C = np.array([[0, 1, 1, 1], [-1, 0, 1, -1], [-1, -1, 0, 1], [-1, 1, -1, 0]]) / 3 ** .5
def sw(p, a): y = list(p); y[0], y[a + 1] = y[a + 1], y[0]; return IX[tuple(y)]
T = np.array([[sw(p, a) for a in range(4)] for p in PS])
def walk(M, n):
    D = 2 ** M; v = np.zeros((120, 4, D)); v[IX[(0, 1, 2, 3, 4)], 0, 0] = 1; idx = np.arange(D); o = []; rot = ((idx >> 1) | ((idx & 1) << (M - 1))) if M else idx
    for _ in range(n):
        u = np.einsum("ab,pbd->pad", C, v); w = np.zeros_like(u)
        for a in range(4):
            x = u[T[:, a], a]
            if M: y = np.empty_like(x); y[:, rot[idx ^ (a & 1)]] = x; x = y      # write, then turn the ring
            w[:, a] = x
        v = w; r = np.einsum("pad,pbd->ab", v, v); e = np.linalg.eigvalsh(r); e = e[e > 1e-15]; o.append((float(-(e * np.log2(e)).sum()), float(v[IX[(0, 1, 2, 3, 4)], 0, 0] ** 2)))
    return np.array(o), abs((v ** 2).sum() - 1)
if __name__ == "__main__":
    n = 600; o = []
    for M in range(0, 11):
        h, err = walk(M, n); s = h[10:, 0]; f = h[:, 1]; lo = np.nonzero(h[5:, 0] < 1.8)[0]; o.append(dict(M=M, mean=float(s.mean()), lowest=float(s.min()), spread=float(s.std()), best_return=float(f[1:].max()), at=int(f[1:].argmax() + 2), first_dip_below_1_8=int(lo[0] + 6) if len(lo) else None, norm_error=float(err), history=h[:200, 0].round(5).tolist())); print({k: (round(v, 5) if isinstance(v, float) else v) for k, v in o[-1].items() if k != "history"}, flush=True); json.dump(o, open("../data/toe_pass13200_arrow.json", "w"), indent=1)
