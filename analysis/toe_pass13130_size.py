"""Pass 13130a: why did records grow too slowly with the size of a region (13129f)?  There each region counted its own waves (events / longest chain); that ratio settles slowly, so small regions were allowed finer waves than the large one.
New: one and the same limit for all: no wave may swing faster than events happen.  The weight of a wave in iD is (duration / frequency), so the limit is  weight >= c * (duration in ticks), c read off once in the large region.
 own : rule of 13129 (each region counts for itself)     tick : the common limit, duration = longest chain of the region     cube : duration = (events in the region)^(1/d) instead (no chain fluctuations)"""
import json, sys, numpy as np
from multiprocessing import Pool
from toe_pass13129_witness import comm, layers, VOL
from toe_pass13127_confirm import events, height, ent
LS = (.2, .3, .4, .5, .6, .7, .8)


def one(j):
    d, N, s = j; r = np.random.default_rng([d, N, s, 11]); X = events(d, N, r); D = comm(X, d, N * VOL[d]); w, V = np.linalg.eigh(D); at = lambda v, k: float(np.sort(v)[::-1][max(k, 1) - 1:max(k, 1) + 1].mean()); h0 = layers(X).max(); L = at(w, round(N / h0)); p = w > L; a = abs(w) > L; D1 = (V[:, a] * w[a]) @ V[:, a].conj().T; W1 = (V[:, p] * w[p]) @ V[:, p].conj().T; out = []
    for l in LS:
        i = np.nonzero(height(X) < l)[0]; t = np.ix_(i, i); h = layers(X[i]).max(); e = np.linalg.eigvalsh(D[t]); q = dict(l=l, events=len(i), ticks=int(h))
        for n, c in (("own", at(e, round(len(i) / h))), ("tick", L * h / h0), ("cube", L * (len(i) / N)**(1 / d))): S, k = ent(D1[t], W1[t], max(c, 1e-3 * w.max())); q[n] = S; q["waves_" + n] = k // 2
        out.append(q)
    return dict(d=d, N=N, seed=s, ticks=int(h0), rows=out)


PLAN = {2: ((400, 24), (1600, 8), (3000, 3)), 3: ((800, 16), (1600, 6)), 4: ((1800, 5),)}


if __name__ == "__main__":
    d = int(sys.argv[1]); R = []; J = [(d, N, s) for N, k in PLAN[d] for s in range(k)]
    with Pool(2) as P: R = P.map(one, J[::-1], chunksize=1)
    json.dump(R, open(f"data/toe_pass13130_size{d}.json", "w"), indent=1)
    for N, _ in PLAN[d]:
        for n in ("own", "tick", "cube"):
            G = [r for r in R if r["N"] == N]; q = np.array([[x[n] for x in r["rows"]] for r in G]); k = np.mean([[x["waves_" + n] for x in r["rows"]] for r in G], 0); m = q.mean(0); s = np.polyfit(np.log(LS[:4]), np.log(np.maximum(m[:4], 1e-3)) if d > 2 else m[:4], 1)[0]; print(d, N, n, np.round(m, 2), "+-", np.round(q.std(0) / (len(q) - 1)**.5, 2), "waves", np.round(k, 1), "slope", round(s, 2), "want", "1/3 per ln" if d == 2 else d - 2)
