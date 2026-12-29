"""Pass 13128b: a better witness.  13127 split the events once; here many independent halvings vote (their confirmation curves are averaged), in 1+1 and, new, in 2+1 dimensions, where the edge has a length.
2+1, from order alone: number n of events between two events gives their distance, volume = pi tau^3/12, so 1/tau = (pi rho/12 n)^(1/3) (Johnston), K = 1/(2 pi tau).
Without a witness S should grow like the volume (N^1); a quiet field should give the edge, N^(1/3) in 2+1 and (1/6) ln N in 1+1."""
import json, numpy as np
from multiprocessing import Pool
from toe_pass13127_confirm import events, height, ent


def comm(X, d, rho):
    D = X[None] - X[:, None]; C = ((D[..., 0] > 0) & (D[..., 0]**2 >= (D[..., 1:]**2).sum(-1))).astype(np.float32)
    if d == 2: K = C.astype(float) / 2
    else: n = C @ C + 2 * C; K = np.where(C > 0, (np.pi * rho / (12 * np.maximum(n, 1)))**(1 / 3) / (2 * np.pi), 0.)
    return 1j * (K - K.T)


RULES = ("one", "mean.5", "mean.7", "mean.9", "all")          # one split; average of 8 splits above .5/.7/.9; every one of 8 splits above .5


def cuts(M, r, V=8):
    """M = iD of the region.  For each rule: smallest eigenvalue (scale of the full set) that is still confirmed, and how many"""
    n = len(M); h = n // 2; cs, ws = [], []
    if n < 16: return {q: (1e9, 0) for q in RULES}, []
    for _ in range(V):
        p = r.permutation(n); a, b = p[:h], p[h:]; w, U = np.linalg.eigh(M[np.ix_(a, a)]); o = np.argsort(-w)[:h // 2]; w, U = w[o], U[:, o]; Y = M[np.ix_(b, a)] @ U / w; c = np.einsum("ij,ij->j", Y.conj(), M[np.ix_(b, b)] @ Y).real / (np.einsum("ij,ij->j", Y.conj(), Y).real * w); cs.append([c[max(0, i - 2):i + 3].mean() for i in range(len(c))]); ws.append(w)
    c, w = np.array(cs), np.mean(ws, 0); out = {}
    for q, m, t in (("one", c[0], .5), ("mean.5", c.mean(0), .5), ("mean.7", c.mean(0), .7), ("mean.9", c.mean(0), .9), ("all", c.min(0), .5)): z = np.nonzero(~(m > t))[0]; k = int(z[0]) if len(z) else len(m) - 1; out[q] = (2 * float((ws[0] if q == "one" else w)[k]), k)
    return out, c.mean(0)[:120].tolist()


def one(j):
    d, N, s = j; r = np.random.default_rng([d, N, s, 5]); X = events(d, N, r); D = comm(X, d, N * (2 if d == 2 else 12 / np.pi)); w, V = np.linalg.eigh(D); W0 = (V[:, w > 0] * w[w > 0]) @ V[:, w > 0].conj().T; big, curve = cuts(D, r); out = dict(d=d, N=N, seed=s, curve=curve, confirmed={q: big[q][1] for q in RULES}, rows=[]); reg = {l: np.nonzero(height(X) < l)[0] for l in (.5, .7)}; small = {l: cuts(D[np.ix_(i, i)], r)[0] for l, i in reg.items()}
    for l, i in reg.items(): out["rows"].append(dict(rule="none", l=l, events=len(i), S=ent(D[np.ix_(i, i)], W0[np.ix_(i, i)], 1e-9 * w.max())[0], waves=len(i)))
    for q in RULES:
        L = big[q][0]; a = abs(w) > L; p = w > L; D1 = (V[:, a] * w[a]) @ V[:, a].conj().T; W1 = (V[:, p] * w[p]) @ V[:, p].conj().T
        for l, i in reg.items(): S, n = ent(D1[np.ix_(i, i)], W1[np.ix_(i, i)], small[l][q][0]); out["rows"].append(dict(rule=q, l=l, events=len(i), S=S, waves=n))
    return out


if __name__ == "__main__":
    Ns = (300, 600, 1200, 2400); J = [(d, N, s) for d in (2, 3) for N in Ns for s in range({300: 16, 600: 16, 1200: 8, 2400: 4}[N])][::-1]
    with Pool(3) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13128_witness.json", "w"), indent=1)
    for d in (2, 3):
        G = lambda n: [r for r in R if r["d"] == d and r["N"] == n]; pw = lambda y: round(np.polyfit(np.log(Ns), np.log(np.maximum(y, 1e-3)), 1)[0], 2)
        for q in RULES: k = [np.mean([r["confirmed"][q] for r in G(n)]) for n in Ns]; print(d, q, "confirmed", np.round(k, 1), "power", pw(k), "expected", round((d - 1) / d, 2))
        for q in ("none", *RULES):
            for l in (.5, .7): z = [np.array([x["S"] for r in G(n) for x in r["rows"] if x["rule"] == q and x["l"] == l]) for n in Ns]; m = [x.mean() for x in z]; print("  ", q, l, [(round(x.mean(), 2), round(x.std() / (len(x) - 1)**.5, 2)) for x in z], "power", pw(m))
