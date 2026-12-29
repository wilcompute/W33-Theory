"""Pass 13129f: moment rule of 13129c at FIXED density: do records of a smaller diamond inside a larger one grow with its edge?  Sizes l of the big diamond; one number of waves per region, counted from order alone."""
import json, numpy as np
from multiprocessing import Pool
from toe_pass13129_witness import comm, layers, VOL
from toe_pass13127_confirm import events, height, ent


def one(j):
    d, N, s = j; r = np.random.default_rng([d, N, s, 11]); X = events(d, N, r); D = comm(X, d, N * VOL[d]); w, V = np.linalg.eigh(D); at = lambda v, Y: (lambda k: float(np.sort(v)[::-1][k - 1:k + 1].mean()))(max(1, round(len(Y) / layers(Y).max()))); L = at(w, X); p = w > L; a = abs(w) > L; D1 = (V[:, a] * w[a]) @ V[:, a].conj().T; W1 = (V[:, p] * w[p]) @ V[:, p].conj().T; out = []
    for l in (.2, .3, .4, .5, .6, .7, .8): i = np.nonzero(height(X) < l)[0]; t = np.ix_(i, i); S, n = ent(D1[t], W1[t], max(at(np.linalg.eigvalsh(D[t]), X[i]), 1e-3 * w.max())); out.append(dict(l=l, S=S, events=len(i), waves=n))
    return dict(d=d, N=N, seed=s, rows=out)


if __name__ == "__main__":
    J = [(2, 1600, s) for s in range(12)] + [(3, 1600, s) for s in range(12)] + [(3, 2400, s) for s in range(4)]
    with Pool(5) as P: R = P.map(one, J[::-1], chunksize=1)
    json.dump(R, open("data/toe_pass13129_size.json", "w"), indent=1)
    for d, N in ((2, 1600), (3, 1600), (3, 2400)):
        q = np.array([[x["S"] for x in r["rows"]] for r in R if (r["d"], r["N"]) == (d, N)]); m = q.mean(0); print(d, N, np.round(m, 2), "+-", np.round(q.std(0) / (len(q) - 1)**.5, 2), "events", [x["events"] for x in R[-1 if d == 2 else 0]["rows"]], "slope", np.polyfit(np.log([.2, .3, .4, .5]), np.log(m[:4]) if d > 2 else m[:4], 1)[0])
