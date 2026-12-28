"""Pass 13115: reversible soup with a block copier.  Can programs longer than one symbol reproduce, inherit, improve?

Only the first program of a pair runs (it acts on its partner).  In pass c, instruction 9 copies cell c onto the
partner (XOR in the reversible law) and 10 does so only on blank (reversible law: exchanges blank and letter). The pass
number returns to its start, so copying leaves no waste. (A first version moved the stored heads instead: reversible
copiers then failed after one copy, because the heads did not return.) One 9 copies all 16 cells; the others can carry
inherited information.
Selection test: the evolved winner against the plain ancestor '9000000000000000' in a fresh soup without mutation.
"""
import json, sys, time, numpy as np
from collections import Counter
from numba import njit
L = 16; W = 2 * L


@njit(cache=True)
def step(t, ip, h, rev, s, c):
    op = t[ip]; a, b = h[0], h[1]
    if op == 1: h[0] = (a - s) % W
    elif op == 2: h[0] = (a + s) % W
    elif op == 3: h[1] = (b - s) % W
    elif op == 4: h[1] = (b + s) % W
    elif op == 5 or op == 6:
        if a != ip: t[a] = (t[a] + (s if op == 5 else -s)) % 16
    elif op == 7:
        if b != ip and b != a: t[b] = (t[b] ^ t[a]) if rev else t[a]
    elif op == 8:
        if a != ip and b != a: t[a] = (t[a] ^ t[b]) if rev else t[b]
    elif op == 9: t[L + c] = (t[L + c] ^ t[c]) if rev else t[c]
    elif op == 10:                                   # gentle copy: blank <-> letter, anything else is left alone
        if t[L + c] == 0: t[L + c] = t[c]
        elif rev and t[L + c] == t[c]: t[L + c] = 0


@njit(cache=True)
def run(t, h, rev, s=1):
    for c in range(L):
        for i in range(L): step(t, i if s > 0 else L - 1 - i, h, rev, s, c if s > 0 else L - 1 - c)


@njit(cache=True)
def evolve(S, H, rev, blank, mut, epochs, seed):
    np.random.seed(seed); N = len(S); t = np.zeros(W, np.int64); h = np.zeros(2, np.int64)
    for _ in range(epochs):
        p = np.random.permutation(N)
        for k in range(N // 2):
            a, b = p[2 * k], p[2 * k + 1]; t[:L] = S[a]; t[L:] = S[b]; h[0] = H[a]; h[1] = (H[b] + L) % W
            run(t, h, rev)
            S[a] = t[:L]; S[b] = t[L:]; H[a] = h[0]; H[b] = (h[1] - L) % W
        for _m in range(np.random.poisson(mut * N * L)): S[np.random.randint(N), np.random.randint(L)] = np.random.randint(16)
        for _m in range(np.random.poisson(blank * N)): i = np.random.randint(N); S[i] = 0; H[i] = 0


def fertile(prog, rev):
    n = 0
    for r in range(W):
        t = np.concatenate([prog, np.zeros(L, np.int64)]); h = np.array([r, L]); run(t, h, rev); n += np.array_equal(t[:L], prog) and np.array_equal(t[L:], prog)
    return n


def census(S, rev):
    c = Counter(map(bytes, S.astype(np.uint8))); z = c.pop(bytes(L), 0); rep = []
    for k, n in c.most_common(300):
        v = np.frombuffer(k, np.uint8).astype(np.int64)
        if n > 1 and fertile(v, rev): rep.append((k.hex()[1::2], n, int((v > 0).sum()), int((v == 9).sum()), int((v == 10).sum())))
    tot = sum(x[1] for x in rep)
    return dict(blank=round(z / len(S), 3), replicators=round(tot / len(S), 3), kinds=len(rep), mean_symbols=round(sum(x[1] * x[2] for x in rep) / tot, 2) if tot else 0, winner=rep[0] if rep else None, share_with_gentle_copy=round(sum(x[1] for x in rep if x[4]) / tot, 3) if tot else 0)


ANC = np.array([9] + [0] * 15)
def duel(prog, rev, blank, seed, N=2048, epochs=60):
    """share of prog among (prog, ancestor) after starting equal at 5% each in blank memory"""
    S = np.zeros((N, L), np.int64); H = np.zeros(N, np.int64); S[:N // 20] = prog; S[N // 20:N // 10] = ANC; evolve(S, H, rev, blank, 0.0, epochs, seed)
    a = int((S == prog).all(1).sum()); b = int((S == ANC).all(1).sum()); return a, b


def one(j):
    rev, blank, seed, epochs, N = j; rng = np.random.default_rng(seed); S = rng.integers(0, 16, (N, L)); H = rng.integers(0, W, N); hist = []
    for i in range(8): evolve(S, H, rev, blank, 1e-4, epochs // 8, seed * 100 + i); c = census(S, rev); hist.append((c["replicators"], c["kinds"], c["mean_symbols"]))
    d = None
    if c["winner"]:
        p = np.array([int(x, 16) for x in c["winner"][0]])
        if not np.array_equal(p, ANC): x = [duel(p, rev, blank, s) for s in range(6)]; d = dict(winner=sum(a for a, _ in x), ancestor=sum(b for _, b in x), wins=sum(a > b for a, b in x))
    return dict(reversible=rev, supply=blank, seed=seed, history=hist, **c, duel=d)


if __name__ == "__main__":
    from multiprocessing import Pool
    rng = np.random.default_rng(2)
    for _ in range(3000):
        t = rng.integers(0, 16, W); h = rng.integers(0, W, 2); a, b = t.copy(), h.copy(); run(t, h, True); run(t, h, True, -1); assert (t == a).all() and (h == b).all()
    ep = int(sys.argv[1]) if len(sys.argv) > 1 else 3200
    J = [(rev, b, s, ep, 2048) for s in (1, 2, 3) for rev in (True, False) for b in (0.0, 0.03, 0.1, 0.3)]
    with Pool(9) as p:
        R = []
        for r in p.imap_unordered(one, J): R.append(r); print(*r.values(), flush=True)
    json.dump(dict(L=L, N=2048, epochs=ep, mutation=1e-4, runs=sorted(R, key=lambda r: (not r["reversible"], r["supply"], r["seed"]))), open("data/toe_pass13115_soup.json", "w"), indent=1, default=int)
