"""Pass 13196 A: a second field that fills the missing six units of curvature exactly.
   hidden bundle U = cohomology of  O(-1)^k -> O^(2k+4) -> O(1)^k ,  rank four, symplectic, c1 = 0, c2 = k, index 0  (instanton type; Okonek and Spindler).
 maps: band matrices from x = (z0,z1,z2) and y = (z3,z4,t z0); the entries step up by one clock charge, so the five step clock acts.  f has full rank wherever x or y is not zero: everywhere.
 stability: no sections of U; wedge2 U has exactly one section, the symplectic form, which is not decomposable."""
import itertools, json, sys
import numpy as np
import toe_pass13194_four as F
MO, w, add, rank = F.MO, F.w, F.add, F.rank; P = F.P = 32003
Z = lambda i, c=1: {tuple(int(j == i) for j in range(5)): c % P}
def maps(k, t=7):
    """f: k x (2k+4); J pairs the x block with the reversed y block; g = J f^T"""
    x, y = [Z(0), Z(1), Z(2)], [Z(3), Z(4), Z(0, t)]; n = k + 2; f = [[{} for _ in range(2 * n)] for _ in range(k)]
    for i in range(k):
        for d in range(3): f[i][i + d] = x[d]; f[i][n + i + d] = y[d]
    return f, n
def solve_J(k, t=7):
    """all antisymmetric J with f J f^T = 0 (linear algebra)"""
    f, n = maps(k, t); N = 2 * n; pr = list(itertools.combinations(range(N), 2)); rows = []; ix = {(i, j, m): r for r, (i, j, m) in enumerate((i, j, m) for i in range(k) for j in range(i, k) for m in MO[2])}; A = np.zeros((len(ix), len(pr)), np.int64)
    for c, (a, b) in enumerate(pr):
        for i in range(k):
            for j in range(i, k):
                for s, p, q in ((1, a, b), (-1, b, a)):
                    for m, v in F.mul(f[i][p], f[j][q]).items(): A[ix[i, j, m], c] = (A[ix[i, j, m], c] + s * v) % P
    return F.null(A, len(pr)), pr, f, N
def module_rank(src, tgt, D, k, ch=None): return F.V.linear(None, src, tgt, D, k, ch)
def spectrum(k, t=7, seed=0):
    K, pr, f, N = solve_J(k, t); r = np.random.default_rng(seed); n = k + 2
    # clock charges of summands: row i has shift -i ; column j (x block) shift j - 2 i ... fixed by entry weight w = s_col - s_row
    row = [i % 5 for i in range(k)]; col = [None] * N
    for i in range(k):
        for j in range(N):
            for m in f[i][j]:
                s = (w(m) + row[i]) % 5; assert col[j] in (None, s); col[j] = s
    best = None
    for c0 in range(5):                                                    # J of definite charge: s_a + s_b = c0
        keep = [v for v in K if v.any()]; M = np.array([[v[c] if (col[a] + col[b]) % 5 == c0 else 0 for c, (a, b) in enumerate(pr)] for v in keep]); M = np.array([x for x in M if x.any()])
        if not len(M): continue
        J = np.zeros((N, N), np.int64); v = r.integers(1, P, len(M)) @ M % P
        for c, (a, b) in enumerate(pr): J[a, b] = v[c]; J[b, a] = -v[c] % P
        if rank(J) == N: best = (c0, J); break
    if best is None: return dict(k=k, J=False)
    c0, J = best; g = [[F.sum_([{m: v * int(J[a, b]) % P for m, v in f[i][b].items()} for b in range(N) if J[a, b]]) for i in range(k)] for a in range(N)]
    chk = all(not {m: v for m, v in F.sum_(F.mul(f[i][a], g[a][j]) for a in range(N)).items() if v} for i in range(k) for j in range(k))
    al = [None] * k                                                        # shifts of O(-1): w(g_aj) = al_j - col_a
    for j in range(k):
        for a in range(N):
            for m, v in g[a][j].items():
                if v: s = (w(m) + col[a]) % 5; assert al[j] in (None, s); al[j] = s
    B = [(0, s) for s in col]; C = [(1, s) for s in row]; D = [[(i, f[i][a]) for i in range(k) if f[i][a]] for a in range(N)]; h1 = []; h0 = []
    for ch in range(5): A, *_ = module_rank(B, C, D, 0, ch); q = rank(A); h0.append(A.shape[0] - q); h1.append(A.shape[1] - q)
    sur = []
    for d in range(0, 5): A, *_ = module_rank(B, C, D, d); sur.append(A.shape[1] - rank(A))
    # wedge2: a b (degree -1), b b + a c (0), b c (1), c c (2); row of zeroth cohomology; a b = O(-1), a c = O(0), a a = O(-2)
    bb = list(itertools.combinations(range(N), 2)); ac = [(j, i) for j in range(k) for i in range(k)]; bc = [(a, i) for a in range(N) for i in range(k)]; ib = {x: n for n, x in enumerate(bc)}; S0 = [(0, col[a] + col[b]) for a, b in bb] + [(0, al[j] + row[i]) for j, i in ac]; S1 = [(1, col[a] + row[i]) for a, i in bc]; ne = lambda p: {m: -v % P for m, v in p.items()}
    d0 = [[(ib[b, i], f[i][a]) for i in range(k) if f[i][a]] + [(ib[a, i], ne(f[i][b])) for i in range(k) if f[i][b]] for a, b in bb] + [[(ib[a, i], g[a][j]) for a in range(N) if g[a][j]] for j, i in ac]
    cc = list(itertools.combinations_with_replacement(range(k), 2)); ic = {x: n for n, x in enumerate(cc)}; d1 = [[(ic[min(i, j), max(i, j)], f[j][a]) for j in range(k) if f[j][a]] for a, i in bc]; S2 = [(2, row[i] + row[j]) for i, j in cc]; h = []
    for ch in range(5): X, *_ = module_rank(S0, S1, d0, 0, ch); Y, *_ = module_rank(S1, S2, d1, 0, ch); a, b = rank(X), rank(Y); h.append([X.shape[0] - a, X.shape[1] - a - b, Y.shape[1] - b])
    return dict(k=k, J=True, complex_ok=chk, h0=h0, h1=h1, surjective=sur, wedge2=h, J_dim=len(K))
if __name__ == "__main__":
    o = [spectrum(k) for k in map(int, sys.argv[1].split(","))]; [print(x, flush=True) for x in o]; json.dump(o, open("../data/toe_pass13196_hidden.json", "w"), indent=1)
