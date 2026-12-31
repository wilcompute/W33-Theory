"""Pass 13170 D: light from finite pieces.  A link carries one of N angles.  q witnesses (loops + own value) with sharpness k: odds |sum of hands|^q-like, exact on the N angles:
 q=2: |sum_j exp(k(cos(v-v_j)-1)/2)|^2 ;  general q: (sum_j exp(k(cos-1)/q))^q.   Kept?  and if kept: frozen (no waves: loops exactly closed) or alive (loops tremble, order stays)?
usage: pieces.py q L steps seed N,N k,k"""
import json, os, sys
import numpy as np
from toe_pass13168_gauge import ask
HERE = os.path.dirname(os.path.abspath(__file__))


def run(N, q, k, L, steps, seed, d=4):
    r = np.random.default_rng(seed); U = np.zeros((d,) + (L,) * d, np.int16); par = np.indices((L,) * d).sum(0) % 2; tr = []; ker = np.exp(k * (np.cos(2 * np.pi * np.arange(N) / N) - 1) / q)
    for t in range(steps):
        for m in range(d):
            for h in (0, 1):
                A = np.concatenate([ask(U, m, d, N), U[m][None]]); p = sum(ker[(np.arange(N).reshape((N,) + (1,) * d) - a[None]) % N] for a in A) ** q
                c = np.cumsum(p, 0); v = (c <= r.random(c.shape[1:]) * c[-1]).sum(0); U[m] = np.where(par == h, v, U[m])
        if t >= steps // 2 and t % 4 == 0:
            z = np.exp(2j * np.pi * U / N); D = np.stack([(U[m] - a) % N for m in range(d) for a in ask(U, m, d, N)]); tr.append([np.cos(2 * np.pi * D / N).mean(), (D == 0).mean(), np.mean([abs(np.prod(z[m], axis=m).mean()) for m in range(d)])])
    a = np.mean(tr, 0); return dict(N=N, witnesses=q, sharp=k, L=L, seed=seed, loop=float(a[0]), exactly_closed=float(a[1]), around=float(a[2]))


if __name__ == "__main__":
    q, L, st, sd = map(int, sys.argv[1:5]); rows = [run(int(N), q, float(k), L, st, sd) for N in sys.argv[5].split(",") for k in sys.argv[6].split(",")]
    json.dump(rows, open(HERE + f"/../data/toe_pass13170_pieces_{q}_{L}_{sd}_{sys.argv[5].replace(',', '-')}.json", "w"), indent=1)
    for x in rows: print("q", q, "N", x["N"], "k", x["sharp"], f"loop={x['loop']:.3f} closed={x['exactly_closed']:.3f} around={x['around']:.3f}")
