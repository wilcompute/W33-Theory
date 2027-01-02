"""Pass 13204 D: the same with mixtures of blocks of equal clock charge: b_0 with b_3, b_1 with b_4, b_2 with b_5.  one covector (x,y) per pair, over a small field so that all ratios can be tried.
 first: single covectors avoided by all d-bars and by at least three doublets.  then pairs of covectors avoided by ALL matter together."""
import sys, json, itertools
import numpy as np
import toe_pass13194_four as F
import toe_pass13203_down as D
import toe_pass13204_slow as L
import toe_pass13204_why as Y
def data(s, seed, p):
    L.setp(p); q, b, v = D.build(s, 2, seed)
    if [len(v.bars(c)) for c in range(3)] != [4, 3, 4]: return None
    M = {}
    for c in (1, 0):
        ix, R = Y.exact(v, c); B = v.bars(c); X = np.zeros((len(B), len(ix)), np.int64)
        for i, x in enumerate(B):
            for k, a in x.items(): X[i, ix[k]] = a
        M[c] = (ix, F.rref(R)[0], X)
    return v, M
def image(ix, A, cov):
    """columns: for each covector {block: coefficient} the combined component"""
    o = []
    for cv in cov:
        T = {}
        for (n, m), i in ix.items():
            if n[1] in cv: T.setdefault(m, []).append((i, cv[n[1]]))
        o.append(np.stack([sum(A[:, i] * a for i, a in t) % F.P for t in T.values()], 1))
    return np.hstack(o)
def leak(M, c, cov): ix, R, X = M[c]; a, b = image(ix, R, cov), image(ix, X, cov); rk = lambda A: int(F.rank(A.copy())); return rk(np.vstack([a, b])) - rk(a)
def search(s, seed=1, p=31):
    d = data(s, seed, p)
    if d is None: return None
    v, M = d; one = {}
    for a in (0, 1, 2):
        for t in [(1, y) for y in range(p)] + [(0, 1)]:
            cv = {a: t[0], a + 3: t[1]}; l = (leak(M, 1, [cv]), leak(M, 0, [cv]))
            if l[0] == 0 or l[1] <= 1: one[(a, t)] = l
    two = {}
    K = list(one)
    for x, y in itertools.combinations(K, 2):
        if x[0] == y[0]: continue
        cov = [{k[0]: k[1][0], k[0] + 3: k[1][1]} for k in (x, y)]; l = (leak(M, 1, cov), leak(M, 0, cov))
        if l[0] == 0 or l[1] <= 1: two[(x, y)] = l
    return one, two
if __name__ == "__main__":
    o = []
    for a in sys.argv[1:]:
        for sd in range(1, 9):
            r = search(int(a), sd)
            if r is None: continue
            full = [str(k) for k, l in r[1].items() if l[0] == 0 and l[1] <= 1]; x = dict(support=int(a), seed=sd, prime=31, d_only=sum(l[0] == 0 for l in r[1].values()), L_only=sum(l[1] <= 1 for l in r[1].values()), all_matter=full); o.append(x); print(x if len(full) < 4 else (a, sd, len(full)), flush=True)
            if len([y for y in o if y["support"] == int(a)]) == 2: break
    json.dump(o, open("C:/Users/wiljd/AppData/Local/Temp/mix_%s.json" % sys.argv[1], "w"))
