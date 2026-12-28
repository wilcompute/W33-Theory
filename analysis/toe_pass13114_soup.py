"""Pass 13114, idea 5: self-copying programs under reversible and irreversible laws.

A soup of N programs of L four-bit cells. Pairs are joined and executed. The instruction
pointer walks the 2L cells cyclically; two data heads are stored with the programs, so in the
reversible law every interaction is a bijection of the pair's full state (tested).
Copy instruction:  irreversible  tape[h1] = tape[h0];  reversible  tape[h1] ^= tape[h0].
The XOR copies exactly when the target is blank.
"""
import json, sys, time, numpy as np
from collections import Counter
from numba import njit

L = 16


@njit(cache=True)
def step(t, ip, h, rev, sgn):
    """One instruction; sgn=-1 undoes it (reversible law only)."""
    op = t[ip]; n = 2 * L
    if op == 1: h[0] = (h[0] - sgn) % n
    elif op == 2: h[0] = (h[0] + sgn) % n
    elif op == 3: h[1] = (h[1] - sgn) % n
    elif op == 4: h[1] = (h[1] + sgn) % n
    elif op == 5:
        if h[0] != ip: t[h[0]] = (t[h[0]] + sgn) % 16
    elif op == 6:
        if h[0] != ip: t[h[0]] = (t[h[0]] - sgn) % 16
    elif op == 7:
        if h[1] != ip and h[1] != h[0]: t[h[1]] = (t[h[1]] ^ t[h[0]]) if rev else t[h[0]]
    elif op == 8:
        if h[0] != ip and h[1] != h[0]: t[h[0]] = (t[h[0]] ^ t[h[1]]) if rev else t[h[1]]


@njit(cache=True)
def run(t, h, rev, rounds):
    for _ in range(rounds):
        for ip in range(2 * L): step(t, ip, h, rev, 1)


@njit(cache=True)
def unrun(t, h, rounds):
    for _ in range(rounds):
        for ip in range(2 * L - 1, -1, -1): step(t, ip, h, True, -1)


@njit(cache=True)
def evolve(S, H, rev, blank, mut, epochs, rounds, seed):
    np.random.seed(seed); N = len(S); t = np.zeros(2 * L, np.int64); h = np.zeros(2, np.int64)
    for _ in range(epochs):
        p = np.random.permutation(N)
        for k in range(N // 2):
            a, b = p[2 * k], p[2 * k + 1]
            t[:L] = S[a]; t[L:] = S[b]; h[0] = H[a]; h[1] = (H[b] + L) % (2 * L)
            run(t, h, rev, rounds)
            S[a] = t[:L]; S[b] = t[L:]; H[a] = h[0]; H[b] = (h[1] - L) % (2 * L)
        for _m in range(np.random.poisson(mut * N * L)):
            S[np.random.randint(N), np.random.randint(L)] = np.random.randint(16)
        for _m in range(np.random.poisson(mut * N)): H[np.random.randint(N)] = np.random.randint(2 * L)
        if blank > 0:
            for _m in range(np.random.poisson(blank * N)):
                i = np.random.randint(N); S[i] = 0; H[i] = 0


def copies(prog, rev, rounds, trials=1):
    """Does this program, met with a blank partner, leave two copies of itself?"""
    good = 0
    for r in range(2 * L):
        t = np.concatenate([prog, np.zeros(L, np.int64)]); h = np.array([r, L])
        run(t, h, rev, rounds)
        good += np.array_equal(t[:L], prog) and np.array_equal(t[L:], prog)
    return good


def census(S, rev, rounds):
    c = Counter(map(bytes, S.astype(np.uint8))); z = bytes(L)
    blanks = c.pop(z, 0) / len(S)
    top = c.most_common(200)
    rep = 0; best = None; rich = 0; rbest = None
    for k, n in top:
        g = copies(np.frombuffer(k, np.uint8).astype(np.int64), rev, rounds)
        if g and len(set(k)) > 1:
            rep += n; best = best or (k.hex()[1::2], n, int(g))
            if sum(x > 0 for x in k) >= 3: rich += n; rbest = rbest or (k.hex()[1::2], n, int(g))   # not a one-symbol copier
    return dict(blank_fraction=round(blanks, 4), top_count=top[0][1] if top else 0, top=top[0][0].hex()[1::2] if top else "",
                replicators_in_top200=round(rep / len(S), 4), best_replicator=best, rich_replicators=round(rich / len(S), 4), best_rich=rbest)


def cell_entropy(S):
    p = np.bincount(S.ravel(), minlength=16) / S.size; p = p[p > 0]; return float(-(p * np.log2(p)).sum())


def bijection_test(n=20000):
    rng = np.random.default_rng(1)
    for _ in range(n):
        t = rng.integers(0, 16, 2 * L); h = rng.integers(0, 2 * L, 2); a, b = t.copy(), h.copy()
        run(t, h, True, 4); unrun(t, h, 4)
        assert np.array_equal(t, a) and np.array_equal(h, b)
    return n


def gates():
    """All 9! reversible two-cell gates on three symbols: additive charges versus copying."""
    from itertools import permutations
    P = np.array(list(permutations(range(9))), np.int8); X, Y = np.divmod(np.arange(9), 3); X2, Y2 = P // 3, P % 3
    d = [((X == s).astype(int) + (Y == s) - (X2 == s) - (Y2 == s)) for s in (1, 2)]     # q0=0 gauge: q1*d1+q2*d2=0
    rows = np.stack(d, -1).reshape(len(P), 9, 2)
    g = np.einsum("pia,pib->pab", rows, rows); det = g[:, 0, 0] * g[:, 1, 1] - g[:, 0, 1]**2
    rank = np.where(det != 0, 2, np.where(np.trace(g, axis1=1, axis2=2) != 0, 1, 0)); ncharge = 2 - rank
    out = {"gates": len(P), "with_nontrivial_charge": int((ncharge > 0).sum())}
    bad = 0; ncop = 0; both = 0; full = 0; fullc = 0
    for i in range(len(P)):
        for z in range(3):
            A = [a for a in range(3) if P[i, 3 * a + z] == 3 * a + a]
            if len(A) >= 2:
                ncop += 1; both += ncharge[i] > 0
                if len(A) == 3: full += 1; fullc += ncharge[i] > 0
                if ncharge[i] > 0:   # do the copied letters and the blank differ in any conserved charge?
                    r = rows[i]
                    v = np.array([1, 0]) if not r[:, 0].any() else (np.array([0, 1]) if not r[:, 1].any() else None)
                    vs = [np.array([1, 0]), np.array([0, 1])] if ncharge[i] == 2 else [v if v is not None else next(np.array([-w[1], w[0]]) for w in r if w.any())]
                    for w in vs:
                        q = np.array([0, *w]); assert not (r @ w).any()
                        bad += len({int(q[a]) for a in A} | {int(q[z])}) > 1
    out.update(copiers_two_letters_or_more=ncop, copiers_with_charge=both, copiers_of_all_three=full, of_those_with_charge=fullc, copied_letters_with_different_charge=bad)
    return out


CASES = {  # name: (reversible, blank supply, start)
    "irreversible, no supply": (False, 0.0, "random"), "irreversible, supply 0.03": (False, 0.03, "random"), "irreversible, supply 0.1": (False, 0.1, "random"),
    "reversible, no supply": (True, 0.0, "random"), "reversible, supply 0.01": (True, 0.01, "random"),
    "reversible, supply 0.03": (True, 0.03, "random"), "reversible, supply 0.1": (True, 0.1, "random"), "reversible, supply 0.3": (True, 0.3, "random"),
    "reversible, no supply, blank start": (True, 0.0, "blank")}


def one(job):
    name, seed, epochs, N, mut, rounds = job; rev, bl, start = CASES[name]
    rng = np.random.default_rng(seed); S = rng.integers(0, 16, (N, L)); H = rng.integers(0, 2 * L, N)
    if start == "blank": k = rng.random(N) < 0.9; S[k] = 0; H[k] = 0
    hist = []; chunk = epochs // 10
    for i in range(10):
        evolve(S, H, rev, bl, mut, chunk, rounds, seed * 100 + i); c = census(S, rev, rounds)
        hist.append((chunk * (i + 1), c["replicators_in_top200"], c["rich_replicators"], c["top_count"], round(cell_entropy(S), 3)))
    return dict(case=name, seed=seed, history=hist, **c)


if __name__ == "__main__":
    from multiprocessing import Pool
    test = "--test" in sys.argv; t0 = time.time()
    print("bijection tests", bijection_test(), round(time.time() - t0, 1), "s", flush=True)
    N, epochs, seeds = (2048, 400, 1) if test else (2048, int(sys.argv[1]) if len(sys.argv) > 1 else 4000, 3)
    jobs = [(c, s, epochs, N, 1e-4, 3) for s in range(1, seeds + 1) for c in CASES]
    with Pool(6) as p:
        res = []
        for r in p.imap_unordered(one, jobs):
            res.append(r); print(r["case"], r["seed"], [h[1:] for h in r["history"]][::3], r["blank_fraction"], r["best_replicator"], r["best_rich"], round(time.time() - t0), flush=True)
    if not test:
        g = gates(); print(g)
        json.dump(dict(N=N, L=L, epochs=epochs, mutation=1e-4, rounds=3, runs=sorted(res, key=lambda r: (r["case"], r["seed"])), gates=g), open("data/toe_pass13114_soup.json", "w"), indent=1, default=int)
