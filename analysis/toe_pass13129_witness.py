"""Pass 13129c: which witness is independent enough?  13128: random halves see the same accidents.  New: a witness must PREDICT something nobody used.
 cv   : waves of half A (best k of them) predict the relations inside half B: BB ~ BA AA_k^-1 AB.  k that minimises the squared error; no threshold.  Real waves improve the prediction, accidents spoil it.
 time : A = events with more future than past in the region (order only), B = the others: witnesses stand elsewhere.  A real wave known before is known after: AA_k from AB BB_m^-1 BA, best agreement again by least error.
 moment : no witness at all.  A wave is fixed by what happens at one moment, so there cannot be more waves than places in one moment.  From order alone: places = events / longest chain of events (moments).  Nothing is adjusted.
 widest : the same with the fullest layer instead of the mean one (layer = length of the longest chain that ends at the event)."""
import json, numpy as np
from multiprocessing import Pool
np.seterr(all="ignore")
from toe_pass13127_confirm import events, height, ent
from toe_pass13128_witness import comm as comm3
from toe_pass13127_confirm import comm as comm4
RULES = ("cv", "time", "moment", "widest"); VOL = {2: 2, 3: 12 / np.pi, 4: 24 / np.pi}


def comm(X, d, rho): return (comm4 if d == 4 else comm3)(X, d, rho)


def layers(X):
    """depth of every event: longest chain ending there"""
    o = np.argsort(X[:, 0]); X = X[o]; h = np.ones(len(X), int)
    for i in range(1, len(X)): D = X[i] - X[:i]; q = D[:, 0]**2 >= (D[:, 1:]**2).sum(1); h[i] = 1 + (h[:i][q].max() if q.any() else 0)
    return h


def best(M, a, b):
    """number of waves (pairs) of a that predict M[b,b] best, and the scale of the last one"""
    w, U = np.linalg.eigh(M[np.ix_(a, a)]); o = np.argsort(-abs(w)); w, U = w[o], U[:, o]; Y = M[np.ix_(b, a)] @ U; T = M[np.ix_(b, b)]; G = abs(Y.conj().T @ Y)**2                 # || T - sum y y+/w ||^2, grown wave by wave
    t = np.einsum("ij,ij->j", Y.conj(), T @ Y).real / w; Q = G / np.outer(w, w); c = np.cumsum(np.cumsum(Q, 0), 1).diagonal(); e = (abs(T)**2).sum() - 2 * np.cumsum(t) + c; e = np.nan_to_num(e[1::2], nan=1e99)[:len(a) // 2 - 2]; k = int(np.argmin(e)); return k + 1, float(abs(w[2 * k + 1])), float(e[k] / (abs(T)**2).sum())


def cuts(M, X, d, r, V=4):
    n = len(M); w = np.sort(np.linalg.eigvalsh(M))[::-1]; h = layers(X); at = lambda k: (float(k), float((w[min(k, n // 2 - 1)] + w[min(k, n // 2 - 1) - 1]) / 2), 0.); out = dict(moment=at(max(1, round(n / h.max()))), widest=at(int(np.bincount(h).max())))
    if d == 4 or n < 16: out["cv"] = out["time"] = (0, 1e9, 1.); return out
    z = [(lambda p: best(M, p[:n // 2], p[n // 2:]))(r.permutation(n)) for _ in range(V)]; out["cv"] = (float(np.mean([x[0] for x in z])), 2 * float(np.mean([x[1] for x in z])), float(np.mean([x[2] for x in z])))
    f = (M.imag > 0).sum(1) - (M.imag < 0).sum(1); o = np.argsort(f); z = [best(M, o[:n // 2], o[n // 2:]), best(M, o[n // 2:], o[:n // 2])]; k = int(round(np.mean([x[0] for x in z]))); out["time"] = (k, at(k)[1], float(np.mean([x[2] for x in z]))); return out


def one(j):
    d, N, s = j; r = np.random.default_rng([d, N, s, 9]); X = events(d, N, r); D = comm(X, d, N * VOL[d]); w, V = np.linalg.eigh(D); big = cuts(D, X, d, r); out = dict(d=d, N=N, seed=s, big=big, rows=[])
    for l in (.5, .7):
        i = np.nonzero(height(X) < l)[0]; t = np.ix_(i, i); sm = cuts(D[t], X[i], d, r)
        for q in RULES[2 * (d == 4):]:
            L = big[q][1]; a = abs(w) > L; p = w > L; D1 = (V[:, a] * w[a]) @ V[:, a].conj().T; W1 = (V[:, p] * w[p]) @ V[:, p].conj().T; S, n = ent(D1[t], W1[t], max(sm[q][1], 1e-3 * w.max())); out["rows"].append(dict(rule=q, l=l, S=S, waves=n))
    return out


if __name__ == "__main__":
    Ns = (300, 600, 1200, 2400); J = [(d, N, s) for d in (2, 3, 4) for N in Ns for s in range({300: 16, 600: 12, 1200: 8, 2400: 4}[N])][::-1]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13129_witness.json", "w"), indent=1)
    for d in (2, 3, 4):
        G = lambda n: [r for r in R if r["d"] == d and r["N"] == n]; pw = lambda y: round(float(np.polyfit(np.log(Ns), np.log(np.maximum(y, 1e-3)), 1)[0]), 2)
        for q in RULES[2 * (d == 4):]:
            k = [float(np.mean([r["big"][q][0] for r in G(n)])) for n in Ns]; print(d, q, "waves", np.round(k, 1), "power", pw(k), "want", round((d - 1) / d, 2), "error left", [round(float(np.mean([r["big"][q][2] for r in G(n)])), 3) for n in Ns])
            for l in (.5, .7): z = [np.array([x["S"] for r in G(n) for x in r["rows"] if x["rule"] == q and x["l"] == l]) for n in Ns]; print("    S", l, [(round(float(x.mean()), 2), round(float(x.std() / (len(x) - 1)**.5), 2)) for x in z], "power", pw([x.mean() for x in z]), "want", "1/6..1/3 ln" if d == 2 else round((d - 2) / d, 2))
