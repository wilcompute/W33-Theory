"""Pass 13140a2: do two mistakes meet?  Extra + gap (can they cancel to a perfect space, E = 0?) and two extras (do they bind, E < 22?),
starting side by side, warmed and cooled three times."""
import json
from multiprocessing import Pool

from toe_pass13140_defect import World, dist, group, torus


def one(a):
    pat, kind, seed, steps = a
    T, P, A = torus(pat, 4)
    W = World(T, [seed, 77])
    N = len(P)
    c = T[int(W.r.integers(len(T)))]
    near = sorted(T, key=lambda t: min(dist(P, A, 4, t[0], c[0]), 9) + (len(set(t) & set(c)) > 0) * 99)
    W.insert(c, N)
    if kind == "two extras":
        W.insert(near[int(W.r.integers(4))], N + 1)
    else:
        next(v for t in near for v in t if W.remove(int(v)))
    s, ends, best = W.E, [], W.E
    for i in range(steps):
        W.step(0.68 * (1 - (3 * i % steps) / steps) + 0.12)
        best = min(best, W.E)
        if (3 * (i + 1)) % steps < 3:
            ends.append(int(W.E))
        if W.E == 0:
            break
    return dict(pattern=pat, kind=kind, seed=seed, start=int(s), ends=ends, least=int(best), at=i, groups=[g[0] for g in group(W, P, A, 4)])


if __name__ == "__main__":
    J = [(p, k, s, 330000) for k in ("extra+gap", "two extras") for p in ("Z", "A15") for s in range(6)]
    with Pool(5) as p:
        R = []
        for x in p.imap(one, J):
            R.append(x)
            print(x, flush=True)
    json.dump(R, open("../data/toe_pass13140_meet.json", "w"), indent=1)
