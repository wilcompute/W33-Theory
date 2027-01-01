"""Pass 13201 H: why do even rings of blank bits remember the start better?  the ring turns one place per tick.  tests: (a) the written record and the puzzle parity (each tick swaps two things, so parity alternates), (b) return chance only at ticks that are multiples of the ring length, (c) a ring that turns two places, where the odd/even rule should change."""
import json
import numpy as np
import toe_pass13200_arrow as A
def walk(M, n, turn=1, bit=lambda a: a & 1):
    D = 2 ** M; v = np.zeros((120, 4, D)); s = A.IX[(0, 1, 2, 3, 4)]; v[s, 0, 0] = 1; idx = np.arange(D); rot = idx.copy()
    for _ in range(turn if M else 0): rot = (rot >> 1) | ((rot & 1) << (M - 1))
    f = []
    for _ in range(n):
        u = np.einsum("ab,pbd->pad", A.C, v); w = np.zeros_like(u)
        for a in range(4): y = np.empty((120, D)); y[:, rot[idx ^ (bit(a) if M else 0)]] = u[A.T[:, a], a]; w[:, a] = y
        v = w; f.append(float(v[s, 0, 0] ** 2))
    return np.array(f)
if __name__ == "__main__":
    o = []
    for M in range(1, 10):
        r = dict(M=M)
        for nm, kw in (("one", {}), ("two", dict(turn=2)), ("other_bit", dict(bit=lambda a: a >> 1))):
            f = walk(M, 600, **kw); k = int(f[1:].argmax()) + 2; r[nm] = dict(best=float(f[1:].max()), at=k, odd_ticks_max=float(f[0::2].max()), at_over_M=k / M)
        o.append(r); print(M, {n: (round(r[n]["best"], 3), r[n]["at"], "%.1e" % r[n]["odd_ticks_max"]) for n in ("one", "two", "other_bit")}, flush=True)
    json.dump(o, open("../data/toe_pass13201_ring.json", "w"), indent=1)
