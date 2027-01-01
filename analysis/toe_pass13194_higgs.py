"""Pass 13194 B: the one clean case of 'four'.  tune one number so that a second pair of doublets becomes massless; does it couple, and with which rank?
 chains: family mode charge = minus clock charge of the piece.  a=1 (colour) b=2 (weak): Q 2, d 1, u 0, L and e 4, N 3."""
import itertools, json
import numpy as np
import toe_pass13194_four as F
P = F.P; CASE = dict(be=(0, 1, 2, 3, 4), o=(0, 1, 4), ga=(0, 2, 3)); MODE = dict(Q=2, d=1, u=0, L=4, e=4, N=3)
def block(b, c): return b.tens(c)
def drop(b, c): return b.tens(c)[0][3]
def minorval(b, c, sel):                                                   # determinant of a fixed square block of the last map, maximal rank at generic point
    A = b.tens(c)[1][2]; r, q = sel; return det(A[np.ix_(r, q)])
def det(A):
    A = A.copy() % P; d = 1
    for j in range(len(A)):
        k = np.nonzero(A[j:, j])[0]
        if not len(k): return 0
        k = k[0] + j
        if k != j: A[[j, k]] = A[[k, j]]; d = -d
        d = d * int(A[j, j]) % P; A[j] = A[j] * pow(int(A[j, j]), -1, P) % P; o = np.arange(j + 1, len(A)); A[o] = (A[o] - A[o, j][:, None] * A[j]) % P
    return d % P
def tune(seed, c=2, tries=40):
    """charge block: coker of the last map jumps where its rank drops; walk along lines x0+t x1 over the field and test many t by rank"""
    r = np.random.default_rng(seed); b = F.V(**CASE, seed=seed); m, d = b.wedge(); return b
def modes(b, c):                                                           # functionals on sections of O(2)^3 with charge c that kill the image of B; returns dual basis and a complement
    B = [(b.db[j], b.sb[j]) for j in range(8)]; C = [(2, t) for t in b.ga]; D = [[(i, b.f[i][j]) for i in range(3)] for j in range(8)]; A, _, T = b.linear(B, C, D, 0, c); R, p = F.rref(A); free = [k for k in range(len(T)) if k not in p]; L = list(T); return [L[k] for k in free]
def yukawa(b, c1, c2):
    """products of modes -> cokernel of  B*C -> S2 C  (functionals)"""
    m, d = b.wedge(); c = (c1 + c2) % 5; A, _, T = b.linear(m[2], m[3], d[2], 0, c); K = F.null(A, len(T)) if len(A) else np.eye(len(T), dtype=np.int64)
    cc = {p: n for n, p in enumerate(itertools.combinations_with_replacement(range(3), 2))}; X, Y = modes(b, c1), modes(b, c2); return np.array([[[int(k[T[cc[min(i, j), max(i, j)], F.add(p, q)]]) for j, q in Y] for i, p in X] for k in K])
