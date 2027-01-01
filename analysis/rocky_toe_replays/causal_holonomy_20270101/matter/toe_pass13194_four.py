"""Pass 13194 A: a rank four bundle with three families on the quintic / Z5.   V = cohomology of  O(-1) -> O(1)^5 + O^3 -> O(2)^3 .
 c1 = 0, index -15 (three families of SO(10) after the fold), c2 = 4 (of 10).
 Everything is a graded polynomial complex below degree five, so the quintic never enters: exact linear algebra mod p, split by clock charge.
 charges: a section m e of O(k)_s has charge w(m)+s, w(z_i)=i."""
import itertools, json, sys
from collections import defaultdict, Counter
import numpy as np
P = 32003
def mons(d, n=5):
    if n == 1: return [(d,)]
    return [(i,) + m for i in range(d + 1) for m in mons(d - i, n - 1)]
MO = {d: mons(d) for d in range(0, 9)}; w = lambda m: sum(i * k for i, k in enumerate(m)) % 5; add = lambda a, b: tuple(x + y for x, y in zip(a, b))
def mul(f, g):
    o = defaultdict(int)
    for a, x in f.items():
        for b, y in g.items(): o[add(a, b)] = (o[add(a, b)] + x * y) % P
    return {k: v for k, v in o.items() if v}
def rref(A):
    A = np.array(A, np.int64) % P; r = 0; piv = []
    for j in range(A.shape[1]):
        k = np.nonzero(A[r:, j])[0]
        if not len(k): continue
        k = k[0] + r; A[[r, k]] = A[[k, r]]; A[r] = A[r] * pow(int(A[r, j]), -1, P) % P; o = np.nonzero(A[:, j])[0]; o = o[o != r]; A[o] = (A[o] - A[o, j][:, None] * A[r]) % P; piv.append(j); r += 1
        if r == A.shape[0]: break
    return A[:r], piv
rank = lambda A: 0 if 0 in np.shape(A) else len(rref(A)[1])
def null(A, n):                                                            # kernel of row vectors x with A x = 0
    if not len(A): return np.eye(n, dtype=np.int64)
    R, p = rref(A); fr = [j for j in range(n) if j not in p]; N = np.zeros((len(fr), n), np.int64)
    for i, j in enumerate(fr):
        N[i, j] = 1
        for r, q in enumerate(p): N[i, q] = -R[r, j] % P
    return N
class V:
    """be: 5 charges of O(1), o: 3 of O, ga: 3 of O(2), al = 0 of O(-1)."""
    def __init__(s, be, o, ga, seed=0, M=None, x=None):
        s.be, s.o, s.ga = be, o, ga; r = np.random.default_rng(seed); s.rng = r
        s.M = r.integers(1, P, (3, 5)) if M is None else M
        s.lin = [[{tuple(int(k == (be[j] - ga[i]) % 5) for k in range(5)): int(s.M[i, j])} for j in range(5)] for i in range(3)]
        s.l = [{tuple(int(k == -o[a] % 5) for k in range(5)): 1} for a in range(3)]
        s.un = [("q", j, m) for j in range(5) for m in MO[2] if w(m) == -be[j] % 5] + [("F", (i, a), m) for i in range(3) for a in range(3) for m in MO[2] if w(m) == (o[a] - ga[i]) % 5]
        ix = {(i, m): n for n, (i, m) in enumerate((i, m) for i in range(3) for m in MO[3])}; A = np.zeros((len(ix), len(s.un)), np.int64)
        for c, (t, j, m) in enumerate(s.un):
            if t == "q":
                for i in range(3):
                    for e, v in s.lin[i][j].items(): A[ix[i, add(e, m)], c] += v
            else:
                for e, v in s.l[j[1]].items(): A[ix[j[0], add(e, m)], c] += v
        s.K = null(A, len(s.un)); s.setx(r.integers(0, P, len(s.K)) if x is None else x)
    def setx(s, x):
        s.x = x; y = x @ s.K % P; s.q = [{} for _ in range(5)]; F = [[{} for _ in range(3)] for _ in range(3)]
        for c, (t, j, m) in enumerate(s.un):
            if y[c]: (s.q[j] if t == "q" else F[j[0]][j[1]])[m] = int(y[c])
        s.f = [s.lin[i] + F[i] for i in range(3)]; s.g = s.q + s.l; s.db = [1] * 5 + [0] * 3; s.sb = list(s.be) + list(s.o)
    def linear(s, src, tgt, D, k, ch=None):                                # D[src index] = list of (tgt index, poly); modules are lists of (degree, shift)
        B = [(a, m) for a, (d, t) in enumerate(src) if d + k >= 0 for m in MO[d + k] if ch is None or (w(m) + t) % 5 == ch]; T = {v: n for n, v in enumerate((a, m) for a, (d, t) in enumerate(tgt) if d + k >= 0 for m in MO[d + k] if ch is None or (w(m) + t) % 5 == ch)}
        A = np.zeros((len(B), len(T)), np.int64)
        for r, (a, m) in enumerate(B):
            for b, f in D[a]:
                for e, v in f.items(): A[r, T[b, add(e, m)]] = (A[r, T[b, add(e, m)]] + v) % P
        return A, B, T
    def wedge(s):
        """second exterior power: degrees -1,0,1,2"""
        A = [(s.db[j] - 1, s.sb[j]) for j in range(8)]; pr = list(itertools.combinations(range(8), 2)); pi = {p: n for n, p in enumerate(pr)}; W = [(s.db[i] + s.db[j], s.sb[i] + s.sb[j]) for i, j in pr] + [(1, s.ga[i]) for i in range(3)]
        bc = [(j, i) for j in range(8) for i in range(3)]; bi = {p: n for n, p in enumerate(bc)}; Bc = [(s.db[j] + 2, s.sb[j] + s.ga[i]) for j, i in bc]; cc = list(itertools.combinations_with_replacement(range(3), 2)); ci = {p: n for n, p in enumerate(cc)}; Cc = [(4, s.ga[i] + s.ga[j]) for i, j in cc]; ne = lambda f: {k: -v % P for k, v in f.items()}
        d0 = [[(pi[min(i, j), max(i, j)], s.g[i] if i < j else ne(s.g[i])) for i in range(8) if i != j] + [(28 + i, s.f[i][j]) for i in range(3)] for j in range(8)]
        d1 = [[(bi[j, k], s.f[k][i]) for k in range(3)] + [(bi[i, k], ne(s.f[k][j])) for k in range(3)] for i, j in pr] + [[(bi[j, i], s.g[j]) for j in range(8)] for i in range(3)]
        d2 = [[(ci[min(i, k), max(i, k)], s.f[k][j]) for k in range(3)] for j, i in bc]; return [A, W, Bc, Cc], [d0, d1, d2]
    def tens(s, ch=None):
        m, d = s.wedge(); X = [s.linear(m[i], m[i + 1], d[i], 0, ch)[0] for i in range(3)]; r = [rank(x) for x in X]; n = [X[0].shape[0], X[1].shape[0], X[2].shape[0], X[2].shape[1]]; return [n[0] - r[0], n[1] - r[0] - r[1], n[2] - r[1] - r[2], n[3] - r[2]], X
    def dual(s, ch=None):                                                  # row of third cohomologies, by duality: O^3 -> O^5+O(1)^3 -> O(2)
        pr = [(5, 6), (5, 7), (6, 7)]; A = [(0, -s.sb[i] - s.sb[j]) for i, j in pr]; B = [(1 - s.db[j], -s.sb[j]) for j in range(8)]; d = [[(i, s.g[j]), (j, {k: -v % P for k, v in s.g[i].items()})] for i, j in pr]; e = [[(0, s.g[j])] for j in range(8)]
        X, Y = s.linear(A, B, d, 0, ch)[0], s.linear(B, [(2, 0)], e, 0, ch)[0]; a, b = rank(X), rank(Y); return [X.shape[0] - a, X.shape[1] - a - b, Y.shape[1] - b]
    def fam(s, ch=None):
        B = [(s.db[j], s.sb[j]) for j in range(8)]; C = [(2, t) for t in s.ga]; D = [[(i, s.f[i][j]) for i in range(3)] for j in range(8)]; A, _, T = s.linear(B, C, D, 0, ch); r = rank(A); e = [[(0, s.g[j])] for j in range(5, 8)]; E = s.linear([(0, -t) for t in s.o], [(1, 0)], e, 0, ch)[0]; k = rank(E); return A.shape[0] - r, A.shape[1] - r, E.shape[1] - k, E.shape[0] - k        # h0 V, h1 V, h1 V*, h0 V*
    def onto(s, K=6):                                                      # f onto, g nowhere zero on P4?  cokernel dimension in growing degree
        B = [(s.db[j], s.sb[j]) for j in range(8)]; C = [(2, t) for t in s.ga]; D = [[(i, s.f[i][j]) for i in range(3)] for j in range(8)]; o = []
        for k in range(1, K):
            A, _, T = s.linear(B, C, D, k); o.append(A.shape[1] - rank(A))
            if not o[-1]: break
        e = [[(0, s.g[j])] for j in range(8)]; z = []
        for k in range(1, K):
            A = s.linear([(-1 - s.db[j], 0) for j in range(8)], [(0, 0)], e, k)[0]; z.append(A.shape[1] - rank(A))
            if not z[-1]: break
        return o, z
    def check(s): return all(not {k: v for k, v in sum_(mul(s.f[i][j], s.g[j]) for j in range(8)).items() if v} for i in range(3))
def sum_(it):
    o = defaultdict(int)
    for f in it:
        for k, v in f.items(): o[k] = (o[k] + v) % P
    return o
if __name__ == "__main__":
    part, parts = int(sys.argv[1]), int(sys.argv[2]); R = []; n = 0
    for o in itertools.combinations(range(5), 3):
        left = [x for x in range(5) if x not in [(-t) % 5 for t in o]]
        if 2 not in left: continue                                         # the height partner N bar must survive
        u, v = left; bin_ = Counter([2 * u % 5, (u + v) % 5, 2 * v % 5])
        for be in itertools.combinations_with_replacement(range(5), 5):
            qc = Counter((-b) % 5 for b in be)
            if bin_ - qc: continue                                         # the five quadrics must fill the three binary ones
            forced = sorted((-c) % 5 for c in (qc - bin_).elements())
            for ga in itertools.combinations_with_replacement(range(5), 3):
                if (sum(be) + sum(o) - sum(ga)) % 5: continue
                n += 1
                if n % parts != part: continue
                b = V(be, o, ga, 1)
                if len(b.K) == 0: continue
                f = b.fam()
                if f[0] or f[1] != 17: continue
                t, _ = b.tens()
                if t[0] or t[1]: continue
                R.append(dict(o=o, be=be, ga=ga, left=left, forced=forced, free=len(b.K), tens=t, by=[b.tens(c)[0][2] for c in range(5)], row=b.dual(), onto=b.onto()))
    print(n, "cases, kept", len(R)); json.dump(R, open("C:/Users/wiljd/AppData/Local/Temp/four_%d.json" % part, "w"))

