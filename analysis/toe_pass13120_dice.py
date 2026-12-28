"""Pass 13120a: evolution inside ONE unchanging quantum state, any size.
Theorem.  World = places x pages x dice x step counter.  Dice are a row of fresh systems, each in the pure state sum_r sqrt(p_r)|r>; one step U is ONE
fixed permutation: read the counter j, look at dice j, do the reversible soup step it asks for, j -> j+1.  The beginning (founders, blank pages,
dice, counter 0) is a product state.  Psi = sum_t |t>U^t|beginning> is at rest under H = 1/2 sum_t (|t><t|+|t+1><t+1|)x1 - |t+1><t|xU - h.c.
Dice are only read, so in the symbol basis the state at clock t is sum_dice sqrt(p(dice))|soup_t(dice)>|dice>: every count of copiers read at t
equals the average of the ordinary closed soup over dice throws.  Hence the closed soup of 13118b IS a reading of one static state.
 a) exact check on a tiny world.  b) competition: a type that wins a page more often, against the size of the blank reserve (closed soup).
 c) law without dice or steps (13119c), two founders: is the faster copier ahead early, and does more blank space help?"""
import itertools, json, numpy as np
from numba import njit
from multiprocessing import Pool
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import expm_multiply


def tiny(T=4):
    """3 cells x 3 levels, T dice with 4 faces (which ordered neighbour pair copies / a type flip), counter mod T+1"""
    n = 3; pr = np.array([.3, .3, .3, .1]); dims = (3,) * n + (4,) * T + (T + 1,); D = int(np.prod(dims)); X = np.array(np.unravel_index(np.arange(D), dims)); Y = X.copy(); j = X[-1]
    die = np.where(j < T, X[n + np.minimum(j, T - 1), np.arange(D)], -1)
    for f in range(3): a, b = f, (f + 1) % 3; m = die == f; x, y = X[a], X[b]; Y[b] = np.where(m & (x > 0) & (y == 0), x, np.where(m & (x > 0) & (y == x), 0, Y[b]))
    m = die == 3; Y[0] = np.where(m & (X[0] == 1), 2, np.where(m & (X[0] == 2), 1, Y[0])); Y[-1] = (j + 1) % (T + 1); U = np.ravel_multi_index(tuple(Y), dims); assert (np.sort(U) == np.arange(D)).all()
    v = np.zeros(dims)
    for r in itertools.product(range(4), repeat=T): v[(1, 0, 0) + r + (0,)] = np.sqrt(np.prod(pr[list(r)]))
    h = [v.ravel()]
    for _ in range(T): w = np.zeros(D); w[U] = h[-1]; h.append(w)
    P = np.array(h) / np.sqrt(T + 1); R = np.zeros_like(P)
    for t in range(T): u = np.zeros(D); u[U] = P[t]; R[t + 1] += .5 * (P[t + 1] - u); R[t] += .5 * (P[t] - P[t + 1][U])
    q = [[float((s**2 * (X[:n] == k).sum(0)).sum()) for k in (1, 2)] for s in h]; c = np.zeros((T + 1, 2))
    for r in itertools.product(range(4), repeat=T):
        s = [1, 0, 0]; p = np.prod(pr[list(r)]); c[0, 0] += p
        for t, f in enumerate(r):
            if f == 3: s[0] = {0: 0, 1: 2, 2: 1}[s[0]]
            else:
                a, b = f, (f + 1) % 3
                if s[a]: s[b] = s[a] if s[b] == 0 else (0 if s[b] == s[a] else s[b])
            c[t + 1] += p * np.array([s.count(1), s.count(2)])
    return dict(norm=float(np.linalg.norm(R)), dimension=D * (T + 1), state=q, soup=c.tolist(), difference=float(abs(np.array(q) - c).max()))


@njit(cache=True)
def soup(N, reserve, adv, mut, epochs, seed):
    """types 1 (plain) and 2 (better: takes a page more often); 0 blank; 3 junk (a copy onto another type spoils both signs: reversible bookkeeping goes to the page)"""
    np.random.seed(seed); S = np.zeros(N, np.int64); S[:N // 10] = 1; left = int(reserve * N); H = np.zeros((epochs, 3))
    for e in range(epochs):
        p = np.random.permutation(N)
        for k in range(N // 2):
            a, b = p[2 * k], p[2 * k + 1]; x, y = S[a], S[b]
            if x == 0 or x == 3: continue
            if y and left > 0 and np.random.random() < (.2 + adv if x == 2 else .2): left -= 1; y = 0
            S[b] = x if y == 0 else (0 if y == x else (3 if y != 3 else 3 - x))
        for _ in range(np.random.poisson(mut * N)):
            i = np.random.randint(N)
            S[i] = (S[i] + 1 + np.random.randint(3)) % 4
        H[e, 0] = (S == 1).sum() / N; H[e, 1] = (S == 2).sum() / N; H[e, 2] = left / N
    return H


def comp(j):
    R, adv, seed = j; H = soup(20000, R, adv, 1e-3, 1500, seed); s = H[:, 1] / (H[:, 0] + H[:, 1]); return dict(reserve=R, advantage=adv, seed=seed, best_share=float(s.max()), final_share=float(s[-100:].mean()), round_of_best=int(s.argmax()), pages_gone=int((H[:, 2] > 0).sum()), history=[[int(i)] + [float(v) for v in H[i]] for i in np.unique(np.geomspace(1, 1499, 50).astype(int))])


def front(n):
    """line of n cells, type 1 at one end, type 2 (copies 1.6x faster) at the other, blank between; one fixed law"""
    d = 3; D = d**n; idx = np.arange(D); H = csr_matrix((D, D))
    h = np.zeros((9, 9))
    for x, g in ((1, 1.), (2, 1.6)):
        for i, k in ((3 * x + x, 3 * x), (3 * x + x, x)): h[i, k] += g; h[k, i] += g
    for k in range(n - 1):
        a, b = d**(n - 1 - k), d**(n - 2 - k); A, B = idx // a % d, idx // b % d
        for q in range(9):
            v = h[q, A * d + B]; o = v != 0; H = H + csr_matrix((v[o], ((idx + (q // d - A) * a + (q % d - B) * b)[o], idx[o])), shape=(D, D))
    s = np.zeros(D, complex); s[d**(n - 1) + 2] = 1; X = expm_multiply(-1j * H, s, start=0, stop=12, num=49, endpoint=True); c = np.array([[float((abs(x)**2 * sum((idx // d**k % d == y) for k in range(n))).sum()) for y in (1, 2)] for x in X]); sh = c[:, 1] / c.sum(1)
    return dict(cells=n, blank=n - 2, share_of_faster=sh.tolist(), copiers=c.sum(1).tolist(), best=float(sh.max()), late=float(sh[25:].mean()))


if __name__ == "__main__":
    t = tiny(); print({k: t[k] for k in ("norm", "dimension", "difference")}, t["state"][-1])
    with Pool(4) as p: C = p.map(comp, [(R, a, s) for a in (.2, 0.) for R in (0, 1, 3, 10, 30, 100) for s in (1, 2, 3)]); F = p.map(front, [10, 9, 8, 7, 6, 5, 4], chunksize=1)
    json.dump(dict(tiny=t, competition=C, front=F), open("data/toe_pass13120_dice.json", "w"), indent=1)
    for i in range(0, len(C), 3): q = C[i:i + 3]; print("advantage", q[0]["advantage"], "reserve", q[0]["reserve"], "best share", [round(r["best_share"], 2) for r in q], "at", [r["round_of_best"] for r in q], "final", [round(r["final_share"], 2) for r in q], "pages last", q[0]["pages_gone"])
    for f in F: print("line", f["cells"], "best", round(f["best"], 3), "late", round(f["late"], 3), np.round(f["share_of_faster"][::4], 2))
