"""Pass 13149b2: blocks of space-time on untidy flat floors (texts at random, a little evened).  The whole box counts as one cell; wave number k small.
usage: untidy.py N SEED TAU(in mean steps) """
import json
import sys

import numpy as np
from toe_pass13149_blocks import untidy, waves

if __name__ == "__main__":
    N, seed, t = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    C, X = untidy(N, seed)
    a = N ** (-1 / 3)
    out = []
    for d in ([1, 0.3, 0.2],):
        k = 1.0 * np.array(d) / np.linalg.norm(d)
        z, g, n, K = waves(C, X, k, t * a)
        v = -np.log(abs(z)) / (t * a)
        slow = [float(q) for q, y in zip(v, z) if 0 < q < 3 and abs(np.angle(y)) < 1e-4]
        out = dict(texts=N, seed=seed, tau=t * a, k=1.0, lengths=n, pushes=4 * K, gauge_error=float(g), solutions=len(z), expected=2 * (n - 4 * K - 0), slow_waves=slow, on_circle=int((abs(np.log(abs(z))) < 1e-5).sum()), turning=int((abs(np.angle(z)) > 1e-4).sum()), next_fast=float(np.sort(abs(v))[4]) if len(v) > 4 else None)
        print(out, flush=True)
    json.dump(out, open(f"../data/toe_pass13149_untidy_{N}_{seed}.json", "w"), indent=1)
