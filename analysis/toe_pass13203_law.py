"""Pass 13203 H: how much return is left when a fair law writes on M blank bits?
 exact identity: writing a bit on cell j means, for every sign pattern chi on the cells, an extra sign (-1)^bit at the ticks that use a cell with chi = 1.  so   amplitude(M bits) = 2^-M  sum over chi of A_chi ,
 A_chi = return amplitude of the world WITHOUT memory with those signs.  two patterns are not random: chi = 0 and chi = all ones.  the rest behaves like noise of size 1/(number of states).
 prediction: p = (A_0 + A_1)^2 / 4^M  +  2^-M * 2 / 480   (a return is only possible at every second tick, hence the 2)."""
import json
import numpy as np
import toe_pass13200_arrow as A
import toe_pass13202_histories as O
n, N = 600, 480; s0 = A.IX[(0, 1, 2, 3, 4)]; C = A.C.astype(float)
def plain(sg):
    """return amplitude for a batch of sign rows (batch, ticks): factor sg for odd letter at each tick"""
    v = np.zeros((len(sg), 120, 4)); v[:, s0, 0] = 1; o = []
    for t in range(sg.shape[1]):
        u = np.einsum("ab,xpb->xpa", C, v); w = np.empty_like(u)
        for a in range(4): w[:, :, a] = u[:, A.T[:, a], a] * (sg[:, t, None] if a & 1 else 1)
        v = w; o.append(v[:, s0, 0].copy())
    return np.array(o).T
if __name__ == "__main__":
    a = plain(np.array([np.ones(n), -np.ones(n)])); best = int(np.argmax((a.sum(0) ** 2)[1:])) + 1; c = float((a.sum(0) ** 2)[best]); g = np.random.default_rng(3)
    # check the identity exactly for three bits
    cells = g.integers(0, 3, n); chi = np.array([[(x >> j) & 1 for j in range(3)] for x in range(8)]); full = plain(1. - 2 * chi[:, cells]).mean(0); err = float(abs(full ** 2 - O.walk(3, cells)[0]).max())
    rnd = plain(1. - 2 * g.integers(0, 2, (64, n))); noise = float((rnd[:, 50:] ** 2).mean()); rows = []; old = {d["M"]: d["mean_best"] for d in json.load(open("../data/toe_pass13202_histories.json"))}
    for M in range(1, 15):
        r = dict(M=M, coherent=c / 4 ** M, noise=2. ** (1 - M) / N, total=c / 4 ** M + 2. ** (1 - M) / N, seen=old.get(M))
        if M <= 8:
            k = {1: 4, 2: 24, 3: 24, 4: 16, 5: 12, 6: 8, 7: 6, 8: 4}[M]; z = []
            for _ in range(k): j = g.integers(0, M, n); chi = np.array([[(x >> i) & 1 for i in range(M)] for x in range(2 ** M)]); z.append(plain(1. - 2 * chi[:, j]).mean(0)[best] ** 2) if M <= 5 else z.append(float(np.sqrt(O.walk(M, j)[0][best])) ** 2)
            r["measured_at_best_tick"] = float(np.mean(z)); r["spread"] = float(np.std(z) / np.sqrt(k))
        rows.append(r); print({k: (round(v, 7) if isinstance(v, float) else v) for k, v in r.items()}, flush=True)
    res = dict(ticks=n, best_tick=best + 1, a0=float(a[0, best]), a1=float(a[1, best]), c=c, identity_error=err, noise_per_state=noise * N, crossover_bits=float(np.log2(c * N / 2)), rows=rows); print({k: v for k, v in res.items() if k != "rows"}); json.dump(res, open("../data/toe_pass13203_law.json", "w"), indent=1)
