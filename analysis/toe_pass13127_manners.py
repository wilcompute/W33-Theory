"""Pass 13127f: why do polite copiers vanish, even in pores?  Control for 13127d: same worlds with copying errors switched off, or lowered."""
import json
from multiprocessing import Pool
from toe_pass13127_page import *


def run(j):
    mode, b, leak, mut, s = j; r = np.random.default_rng(s); S, O, H, K = fresh(N); G = F.copy(); G[:3] = 8, 9, 10; f = r.random(N) < .05; S[f] = G; O[f] = -1; h = []
    for q in range(40): pores(S, O, H, K, side, b, leak, .003, .001 if b < 40 else 0., mut, 100, 1000 * s + q, mode); h.append(sum(n for x, n in families(S, mode, 1) if 9 in x and 8 in x) / N)
    return dict(mode="restraint" if mode == 1 else "wall", pore=b, leak=leak, errors=mut, seed=s, history=h)


if __name__ == "__main__":
    with Pool(4) as P: R = P.map(run, [(m, b, l, e, s) for m in (1, 2) for b, l in ((40, 1.), (8, .01)) for e in (0., 1e-6, 1e-5, 1e-4) for s in range(3)], chunksize=1)
    json.dump(R, open("data/toe_pass13127_manners.json", "w"), indent=1)
    for m in ("restraint", "wall"):
        for b in (40, 8):
            for e in (0., 1e-6, 1e-5, 1e-4): print(m, b, e, [[round(r["history"][k], 3) for k in (7, 23, 39)] for r in R if (r["mode"], r["pore"], r["errors"]) == (m, b, e)])
