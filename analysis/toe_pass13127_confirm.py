"""Pass 13127a: what removes the surplus records of the quiet state built from order (13126)?  Idea: a wave counts only if a second, independent set of events confirms it.
Split the events of a region at random into halves A and B.  Continue each wave v of A (eigenvalue l of iD) to B by u = iD_BA v / l and ask B for its own value c = u* iD_BB u / (l u*u).  Real waves give c=1.
Cut: the first eigenvalue (running mean of 5) at which c<1/2; nothing is fitted.  Then S as in 13126, with iD and W cut in the big diamond first and again in the small one (13126 forgot the first cut of iD)."""
import json, numpy as np
from multiprocessing import Pool


def events(d, N, r): X = r.random((40 * N, d)) - .5; return X[height(X) < 1][:N]
def height(X): return 2 * (np.sqrt((X[:, 1:]**2).sum(1)) + abs(X[:, 0]))


def comm(X, d, rho):
    D = X[None] - X[:, None]; C = ((D[..., 0] > 0) & (D[..., 0]**2 >= (D[..., 1:]**2).sum(-1))).astype(np.float32); K = C.astype(float) / 2 if d == 2 else np.where((C @ C) > .5, 0, C) * np.sqrt(rho) / (2 * np.pi * 6**.5); return 1j * (K - K.T)


def cut(X, d, rho, r):
    n = len(X); a = r.permutation(n) < n // 2; Y = np.concatenate([X[a], X[~a]]); h = a.sum()
    if d == 2: M = comm(Y, d, rho / 2); AA, BA, BB = M[:h, :h], M[h:, :h], M[h:, h:]
    else:                                                      # links must be found inside the thinned set: a link of A+{b}
        AA, BB = comm(Y[:h], d, rho / 2), comm(Y[h:], d, rho / 2); D = Y[None, :h] - Y[h:, None]; s = (D[..., 0]**2 >= (D[..., 1:]**2).sum(-1)); up, dn = s & (D[..., 0] > 0), s & (D[..., 0] < 0)       # b before a / a before b
        DA = Y[None, :h] - Y[:h, None]; CA = ((DA[..., 0] > 0) & (DA[..., 0]**2 >= (DA[..., 1:]**2).sum(-1))).astype(np.float32); q = np.sqrt(rho / 2) / (2 * np.pi * 6**.5)
        BA = 1j * q * ((up & ((up.astype(np.float32) @ CA) < .5)).astype(float) - (dn & ((dn.astype(np.float32) @ CA.T) < .5)))
    w, V = np.linalg.eigh(AA); o = np.argsort(-w); o = o[w[o] > 1e-6 * w.max()][:h // 2]
    if len(o) == 0: return 1e9, 0, []
    U = BA @ V[:, o] / w[o]; c = np.einsum("ij,ij->j", U.conj(), BB @ U).real / (np.einsum("ij,ij->j", U.conj(), U).real * w[o]); m = np.array([c[max(0, i - 2):i + 3].mean() for i in range(len(c))]); b = np.nonzero(~(m > .5))[0]; k = int(b[0]) if len(b) else len(c) - 1; return 2 * float(w[o][k]), k, np.nan_to_num(c[:60]).tolist()


def ent(D, W, l):
    w, V = np.linalg.eigh(D); q = abs(w) > l; w, V = w[q], V[:, q]; mu = np.linalg.eigvals((V.conj().T @ W @ V) / w[:, None]).real; mu = mu[abs(mu) > 1e-9]; return float((mu * np.log(abs(mu))).sum()), int(q.sum())


def one(j):
    d, N, s = j; r = np.random.default_rng([d, N, s]); X = events(d, N, r); rho = N * (2 if d == 2 else 24 / np.pi); D = comm(X, d, rho); L, k, c = cut(X, d, rho, r); w, V = np.linalg.eigh(D); q = abs(w) > L; D1 = (V[:, q] * w[q]) @ V[:, q].conj().T; p = w > L; W1 = (V[:, p] * w[p]) @ V[:, p].conj().T; rows = []; W0 = (V[:, w > 0] * w[w > 0]) @ V[:, w > 0].conj().T
    for l in (.5, .6, .7, .8, .9):
        i = np.nonzero(height(X) < l)[0]; t = np.ix_(i, i); cl, kl, _ = cut(X[i], d, rho, r); S, n = ent(D1[t], W1[t], cl); S1, _ = ent(D1[t], W1[t], L * l); S0, _ = ent(D[t], W0[t], 1e-9 * w.max()) if d == 2 else (0., 0); rows.append(dict(l=l, S_uncut=S0, events=len(i), S=S, S_scaled_cut=S1, waves=n, cut=cl))
    return dict(d=d, N=N, seed=s, cut=L, confirmed=k, confirm_curve=c, rows=rows)


if __name__ == "__main__":
    J = [(d, N, s) for d, Ns in ((2, (300, 600, 1200)), (4, (500, 900, 1600))) for N in Ns for s in range(12 if d == 2 else 4)][::-1]
    with Pool(4) as P: R = P.map(one, J, chunksize=1)
    json.dump(R, open("data/toe_pass13127_confirm.json", "w"), indent=1)
    for d in (2, 4):
        Ns = sorted({r["N"] for r in R if r["d"] == d}); k = [np.mean([r["confirmed"] for r in R if r["d"] == d and r["N"] == n]) for n in Ns]; print(d, "confirmed waves", dict(zip(Ns, np.round(k, 1))), "power of N", round(np.polyfit(np.log(Ns), np.log(k), 1)[0], 2), "expected", (d - 1) / d, "curve", np.round(np.mean([(r["confirm_curve"] + [0] * 40)[:40] for r in R if r["d"] == d and r["N"] == Ns[-1]], 0)[::4], 2))
        for n in Ns: q = [r["rows"] for r in R if r["d"] == d and r["N"] == n]; print("  N", n, "S(l)", [(x["l"], round(np.mean([y[i]["S"] for y in q]), 2), round(np.std([y[i]["S"] for y in q]) / (len(q) - 1)**.5, 2), round(np.mean([y[i]["S_uncut"] for y in q]), 1)) for i, x in enumerate(q[0])])
