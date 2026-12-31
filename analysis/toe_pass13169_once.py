"""Pass 13169 B: joining the two repairs.  (i) two witnesses, asked ONCE per step: two of the hands (loops + own value) are drawn; if they agree the link takes their
value, if not it keeps its own: no retry, nothing discarded.  (ii) the always-successful version of the other track (L1886) uses the copy step five times, so a fault rate e per use counts as 1-(1-e)^5.
usage: once.py N d L steps seed eps,eps [witnesses]"""
import json, os, sys
import numpy as np
from toe_pass13168_gauge import ask, HERE


def run(N, d, L, steps, seed, eps, wit=2):
    r = np.random.default_rng(seed); U = np.zeros((d,) + (L,) * d, np.int8); par = np.indices((L,) * d).sum(0) % 2; tr = []
    for t in range(steps):
        for m in range(d):
            for q in (0, 1):
                A = np.concatenate([ask(U, m, d, N), U[m][None]]); w = [np.take_along_axis(A, r.integers(0, len(A), (1,) + (L,) * d), 0)[0] for _ in range(wit)]
                v = np.where(np.all([x == w[0] for x in w], 0), w[0], U[m]); v = np.where(r.random(v.shape) < eps, r.integers(0, N, v.shape), v); U[m] = np.where(par == q, v, U[m])
        if t >= steps // 2 and t % 5 == 0: z = np.exp(2j * np.pi * U / N); tr.append([np.mean([(ask(U, m, d, N) == U[m]).mean() for m in range(d)]), np.mean([abs(np.prod(z[m], axis=m).mean()) for m in range(d)])])
    a = np.mean(tr, 0); return dict(N=N, d=d, L=L, seed=seed, eps=eps, witnesses=wit, loops=float(a[0]), around=float(a[1]))


if __name__ == "__main__":
    N, d, L, st, sd = map(int, sys.argv[1:6]); w = int(sys.argv[7]) if len(sys.argv) > 7 else 2; rows = [run(N, d, L, st, sd, float(e), w) for e in sys.argv[6].split(",")]
    json.dump(rows, open(HERE + f"/../data/toe_pass13169_once_{N}_{d}_{L}_{sd}_w{w}.json", "w"), indent=1); print(N, d, L, "w", w, [(q["eps"], round(q["loops"], 3), round(q["around"], 2)) for q in rows])
