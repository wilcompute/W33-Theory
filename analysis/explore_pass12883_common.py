r"""Pass 12883 common: Fermat cubic surface Sx data (lines, standard marking of pass 12882a, Z3 orbits), modular polynomial
arithmetic modulo F = x0^3+x1^3+x2^3+x3^3, and a Cech complex on the affine cover U_k = {x_k != 0} for O_S(mH - Z), Z a sum of
lines.  Ground field F_p with p = 1 mod 3 so that w (cube root of 1) lies in F_p."""
import os, io, contextlib, itertools, json, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
P = int(os.environ.get("P12883", 10009))      # prime, P % 3 == 1
assert all(P % q for q in range(2, int(P ** .5) + 1)) and P % 3 == 1
W = next(a for a in range(2, P) if pow(a, 3, P) == 1)      # primitive cube root of unity mod P
# ---------- surface data via pass 12882a (same marking) ----------
_src = open(os.path.join(HERE, 'explore_pass12882a_balanced_tianyau_bundles.py')).read().split('\nout = {}')[0]
_g = {'__file__': os.path.join(HERE, 'explore_pass12882a_balanced_tianyau_bundles.py'), '__name__': 'x'}
with contextlib.redirect_stdout(io.StringIO()):
    exec(_src, _g)
cls, perm, Mx = _g['surface_data']([1, 1, _g['w'], _g['w'] ** 2])
Kx = _g['integer_kernel'](Mx - np.eye(7, dtype=int))
Qf = _g['Q']; Hcls = _g['Hcls']
# symbolic line data matching fermat_lines(): line index -> ((i,j,a),(k,l,b)) meaning x_i + w^a x_j = 0, x_k + w^b x_l = 0
LINES = []
for pairing in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
    (i, j), (k, l) = pairing
    for a in range(3):
        for b in range(3):
            LINES.append(((i, j, a), (k, l, b)))
cls = np.array(cls)
# orbits of g = diag(1,1,w,w^2)
ORB = []; seen = set()
for a in range(27):
    if a in seen: continue
    o = [a, perm[a], perm[perm[a]]]; seen |= set(o); ORB.append(sorted(set(o)))
def lin(i, j, a):
    """coefficient vector (mod P) of x_i + w^a x_j"""
    v = [0] * 4; v[i] = 1; v[j] = pow(W, a, P); return v
# ---------- polynomial arithmetic mod (P, F) ----------
from functools import lru_cache
@lru_cache(None)
def monos(d):
    return [e for e in itertools.product(range(d + 1), repeat=4) if sum(e) == d]
@lru_cache(None)
def nbasis(d):
    """normal monomials (x0 exponent <= 2) of degree d and index map"""
    if d < 0: return [], {}
    B = [e for e in monos(d) if e[0] <= 2]
    return B, {e: i for i, e in enumerate(B)}
def nf_dict(poly):
    """reduce dict {exp: coef} modulo F (x0^3 -> -(x1^3+x2^3+x3^3)) and P"""
    out = {}; stack = list(poly.items())
    while stack:
        e, c = stack.pop(); c %= P
        if not c: continue
        if e[0] >= 3:
            for t in (1, 2, 3):
                f = list(e); f[0] -= 3; f[t] += 3; stack.append((tuple(f), -c))
        else:
            out[e] = (out.get(e, 0) + c) % P
    return {e: c for e, c in out.items() if c}
def to_vec(poly, d):
    B, ix = nbasis(d); v = np.zeros(len(B), np.int64)
    for e, c in nf_dict(poly).items(): v[ix[e]] = (v[ix[e]] + c) % P
    return v
@lru_cache(None)
def mulmono_mat(d, e):
    """matrix of multiplication by monomial x^e on normal forms: R_d -> R_{d+|e|}"""
    B, _ = nbasis(d); D = d + sum(e); BD, _ = nbasis(D)
    Mt = np.zeros((len(BD), len(B)), np.int64)
    for i, m in enumerate(B):
        Mt[:, i] = to_vec({tuple(a + b for a, b in zip(m, e)): 1}, D)
    return Mt
def mul_poly_mat(poly, d):
    """multiplication by a homogeneous polynomial dict on R_d"""
    deg = sum(next(iter(poly)))
    out = None
    for e, c in poly.items():
        Mt = mulmono_mat(d, e) * (c % P)
        out = Mt if out is None else out + Mt
    return out % P
def vec_poly(v, d):
    B, _ = nbasis(d); return {B[i]: int(c) for i, c in enumerate(v) if c % P}
def poly_mul(f, g):
    out = {}
    for e1, c1 in f.items():
        for e2, c2 in g.items():
            e = tuple(a + b for a, b in zip(e1, e2)); out[e] = (out.get(e, 0) + c1 * c2) % P
    return nf_dict(out)
# ---------- modular linear algebra ----------
def rref(A):
    """row-reduced echelon form mod P; returns (R, pivots)"""
    A = np.array(A, np.int64) % P; r = 0; piv = []
    rows, cols = A.shape
    for c in range(cols):
        if r >= rows: break
        nz = np.nonzero(A[r:, c])[0]
        if not len(nz): continue
        k = r + nz[0]
        if k != r: A[[r, k]] = A[[k, r]]
        A[r] = A[r] * pow(int(A[r, c]), P - 2, P) % P
        col = A[:, c].copy(); col[r] = 0
        nzr = np.nonzero(col)[0]
        if len(nzr): A[nzr] = (A[nzr] - np.outer(col[nzr], A[r])) % P
        piv.append(c); r += 1
    return A[:r], piv
def rank(A):
    if A.size == 0: return 0
    return len(rref(A)[1])
def colspace(A):
    """basis (as columns) of column space"""
    if A.size == 0 or A.shape[1] == 0: return np.zeros((A.shape[0], 0), np.int64)
    R, piv = rref(A.T); return R.T.copy()
def nullspace(A):
    """basis (columns) of right kernel mod P"""
    n = A.shape[1]
    if A.shape[0] == 0: return np.eye(n, dtype=np.int64)
    R, piv = rref(A); free = [c for c in range(n) if c not in piv]
    N = np.zeros((n, len(free)), np.int64)
    for t, f in enumerate(free):
        N[f, t] = 1
        for i, pc in enumerate(piv): N[pc, t] = (-R[i, f]) % P
    return N
def solve(A, b):
    """one solution x of A x = b mod P or None"""
    Ab = np.concatenate([A % P, (b % P).reshape(-1, 1)], 1)
    R, piv = rref(Ab); n = A.shape[1]
    if n in piv: return None
    x = np.zeros(n, np.int64)
    for i, pc in enumerate(piv): x[pc] = R[i, n]
    return x
def in_span(A, b): return solve(A, b) is not None
# ---------- ideals of line configurations and Cech complexes ----------
def line_points(n):
    (i, j, a), (k, l, b) = LINES[n]
    P1 = [0] * 4; P1[j] = 1; P1[i] = (-pow(W, a, P)) % P
    P2 = [0] * 4; P2[l] = 1; P2[k] = (-pow(W, b, P)) % P
    n1 = lin(i, j, a); n2 = lin(k, l, b)
    m1 = [0] * 4; m1[i] = 1; m2 = [0] * 4; m2[k] = 1          # n_r . m_s = delta_rs
    return np.array(P1), np.array(P2), np.array(n1), np.array(n2), np.array(m1), np.array(m2)
def _eval_monos(B, pts):
    E = np.array(B, np.int64)                                   # nb x 4
    out = np.ones((len(pts), len(B)), np.int64)
    for v in range(4):
        pw = np.array([[pow(int(q[v]), int(e), P) for e in E[:, v]] for q in pts], np.int64)
        out = out * pw % P
    return out
def _grad_dot(B, pts, vecs):
    """rows: d/dv monomial at point q (v depends on point)"""
    E = np.array(B, np.int64); out = np.zeros((len(pts), len(B)), np.int64)
    for v in range(4):
        Ev = E.copy(); Ev[:, v] -= 1; ok = E[:, v] > 0
        Ev[~ok, v] = 0
        val = _eval_monos([tuple(e) for e in Ev], pts)
        coef = (E[:, v] % P)[None, :] * np.array([vv[v] for vv in vecs], np.int64)[:, None] % P
        out = (out + val * coef % P * ok[None, :]) % P
    return out
@lru_cache(None)
def ideal_deg(Z, d):
    """basis (columns, ambient normal coordinates of R_d) of the degree-d part of I_Z, Z = tuple of (line, mult)"""
    B, _ = nbasis(d)
    if d < 0: return np.zeros((0, 0), np.int64)
    rows = []
    for n, mult in Z:
        P1, P2, n1, n2, m1, m2 = line_points(n)
        taus = list(range(1, d + 4))
        pts = [(P1 + t * P2) % P for t in taus]
        rows.append(_eval_monos(B, pts))
        if mult >= 2:
            gF = [np.array([3 * int(q[v]) ** 2 % P for v in range(4)]) for q in pts]
            AF = np.array([int(g @ m1) % P for g in gF]); BF = np.array([int(g @ m2) % P for g in gF])
            A = _grad_dot(B, pts, [m1] * len(pts)); Bm = _grad_dot(B, pts, [m2] * len(pts))
            rows.append((A * BF[:, None] - Bm * AF[:, None]) % P)
        assert mult <= 2
    if not rows: return np.eye(len(B), dtype=np.int64)
    return nullspace(np.vstack(rows))
SUBSETS = {i: list(itertools.combinations(range(4), i + 1)) for i in range(4)}
class Cech:
    """Cech complex of O_S(mH - Z) on U_k = {x_k != 0} at pole level N: C^i = sum_J (I_Z)_{N|J|+m} / x_J^N"""
    def __init__(self, Z, m, N):
        self.Z, self.m, self.N = tuple(Z), m, N
        self.deg = {i: N * (i + 1) + m for i in range(4)}
        self.blk = {i: ideal_deg_gen(self.Z, self.deg[i]) for i in range(4)}           # basis of I_Z in that degree
        self.amb = {i: len(nbasis(self.deg[i])[0]) for i in range(4)}
    def dim(self, i): return len(SUBSETS[i]) * self.blk[i].shape[1]
    def delta(self, i):
        """matrix C^i -> C^{i+1} in ambient coordinates (rows: ambient C^{i+1}, cols: I_Z-basis C^i)"""
        Ss, Tt = SUBSETS[i], SUBSETS[i + 1]; N = self.N
        D = np.zeros((len(Tt) * self.amb[i + 1], len(Ss) * self.blk[i].shape[1]), np.int64)
        bi = self.blk[i]; nb = bi.shape[1]
        for r, Jp in enumerate(Tt):
            for t, l in enumerate(Jp):
                J = tuple(x for x in Jp if x != l); c = Ss.index(J)
                e = [0] * 4; e[l] = N
                Mt = mulmono_mat(self.deg[i], tuple(e)) @ bi % P
                D[r * self.amb[i + 1]:(r + 1) * self.amb[i + 1], c * nb:(c + 1) * nb] = (D[r * self.amb[i + 1]:(r + 1) * self.amb[i + 1], c * nb:(c + 1) * nb] + (-1) ** t * Mt) % P
        return D
    def embed(self, i):
        """map from I_Z-basis coords of C^i to ambient coords"""
        nb = self.blk[i].shape[1]; S = SUBSETS[i]
        E = np.zeros((len(S) * self.amb[i], len(S) * nb), np.int64)
        for c in range(len(S)): E[c * self.amb[i]:(c + 1) * self.amb[i], c * nb:(c + 1) * nb] = self.blk[i]
        return E
    def cohomology(self, i):
        """returns (Zbasis, Bbasis, reps): cocycles (I_Z coords), coboundaries (ambient coords of C^i), complement reps (I_Z coords)"""
        if i < 3:
            Dn = self.delta(i); Zc = nullspace(Dn)
        else:
            Zc = np.eye(self.dim(3), dtype=np.int64)
        E = self.embed(i)
        Bb = (self.delta(i - 1) % P) if i > 0 else np.zeros((E.shape[0], 0), np.int64)
        Bb = colspace(Bb) if Bb.shape[1] else Bb
        reps = []; cur = Bb.copy()
        rb = rank(cur) if cur.shape[1] else 0
        for t in range(Zc.shape[1]):
            v = E @ Zc[:, t] % P
            test = np.concatenate([cur, v[:, None]], 1) if cur.shape[1] else v[:, None]
            rt = rank(test)
            if rt > rb: reps.append(Zc[:, t]); cur = test; rb = rt
        return Zc, Bb, (np.array(reps).T if reps else np.zeros((Zc.shape[0], 0), np.int64))
    def amb_vec(self, i, coords): return self.embed(i) @ coords % P
    def split(self, i, ambvec):
        """ambient C^i vector -> dict J -> numerator poly"""
        out = {}
        for c, J in enumerate(SUBSETS[i]):
            out[J] = vec_poly(ambvec[c * self.amb[i]:(c + 1) * self.amb[i]], self.deg[i])
        return out
# ---------- cup products, division by G, residue trace ----------
def cup(da, Na, i, db, Nb, j):
    """Cech cup product of cochains given as dicts J -> numerator poly (levels Na, Nb); result at level Na+Nb"""
    M = Na + Nb; out = {}
    for J in SUBSETS[i + j]:
        Ja, Jb = J[:i + 1], J[i:]
        fa, fb = da.get(Ja, {}), db.get(Jb, {})
        if not fa or not fb: out[J] = {}; continue
        e = [0] * 4
        for l in J: e[l] = M - Na * (l in Ja) - Nb * (l in Jb)
        out[J] = poly_mul(poly_mul(fa, fb), {tuple(e): 1})
    return out, M
def scale(d, f): return {J: poly_mul(g, f) if g else {} for J, g in d.items()}
def add(d1, d2, c=1):
    out = {}
    for J in set(d1) | set(d2):
        g = dict(d1.get(J, {}))
        for e, v in d2.get(J, {}).items(): g[e] = (g.get(e, 0) + c * v) % P
        out[J] = {e: v for e, v in g.items() if v}
    return out
def divide(f, G, dG):
    """exact division f / G in R (normal forms); returns h with G h = f mod F"""
    if not f: return {}
    d = sum(next(iter(f))); Mt = mul_poly_mat(G, d - dG)
    h = solve(Mt, to_vec(f, d)); assert h is not None, 'not divisible'
    return vec_poly(h, d - dG)
def trace(w, M):
    """trace of a Cech 2-cocycle of O_S(-1) at level M: (delta w~)_{0123} = F q in C[x]; coefficient of (x0x1x2x3)^(M-1) in q"""
    num = {}
    J4 = (0, 1, 2, 3)
    for t, l in enumerate(J4):
        J = tuple(x for x in J4 if x != l)
        for e, c in w.get(J, {}).items():
            f = list(e); f[l] += M; f = tuple(f); num[f] = (num.get(f, 0) + (-1) ** t * c) % P
    # divide by F = x0^3 + x1^3 + x2^3 + x3^3 (exact) tracking quotient
    num = {e: c for e, c in num.items() if c}; q = {}
    while True:
        big = [e for e in num if e[0] >= 3]
        if not big: break
        e = max(big, key=lambda e: e[0]); c = num.pop(e)
        g = (e[0] - 3, e[1], e[2], e[3]); q[g] = (q.get(g, 0) + c) % P
        for t in (1, 2, 3):
            f = list(g); f[t] += 3; f = tuple(f); num[f] = (num.get(f, 0) - c) % P
            if not num[f]: num.pop(f)
    assert not num, 'not a cocycle / not divisible by F'
    return q.get((M - 1,) * 4, 0) % P
# ---------- general multiplicities: (I_l^n + F)_d, intersected over lines ----------
def _power_span(n_line, mult, d):
    (i, j, a), (k, l, b) = LINES[n_line]
    u1 = {tuple(1 if t == i else 0 for t in range(4)): 1}; u1[tuple(1 if t == j else 0 for t in range(4))] = pow(W, a, P)
    u2 = {tuple(1 if t == k else 0 for t in range(4)): 1}; u2[tuple(1 if t == l else 0 for t in range(4))] = pow(W, b, P)
    cols = []
    if d < mult: return np.zeros((len(nbasis(d)[0]), 0), np.int64)
    for r in range(mult + 1):
        g = {(0, 0, 0, 0): 1}
        for _ in range(r): g = poly_mul(g, u1)
        for _ in range(mult - r): g = poly_mul(g, u2)
        Mt = mul_poly_mat(g, d - mult)
        cols.append(Mt)
    return colspace(np.concatenate(cols, 1))
@lru_cache(None)
def ideal_deg_gen(Z, d):
    B, _ = nbasis(d)
    if d < 0: return np.zeros((0, 0), np.int64)
    mult = {}
    for n, m in Z: mult[n] = mult.get(n, 0) + m
    cons = []
    for n, m in mult.items():
        Wb = _power_span(n, m, d)
        if Wb.shape[1] == len(B): continue
        cons.append(nullspace(Wb.T).T if Wb.shape[1] else np.eye(len(B), dtype=np.int64))
    if not cons: return np.eye(len(B), dtype=np.int64)
    return nullspace(np.vstack(cons))
def surf_h0(D):
    """h^0 on the cubic surface by the line-subtraction algorithm (pass 12882c)"""
    D = np.array(D, int)
    def chi(D): return 1 + (int(D @ Qf @ D) + int(D @ Qf @ Hcls)) // 2
    for _ in range(400):
        if int(D @ Qf @ Hcls) < 0: return 0
        neg = [l for l in cls if int(D @ Qf @ l) < 0]
        if not neg: break
        D = D - neg[0]
    if not D.any(): return 1
    return chi(D)
def zclass(Z): return sum(m * cls[n] for n, m in Z)
# ---------- stable cohomology: level-N cocycles modulo level-N2 coboundaries ----------
def lift_cochain(C, i, ambvec, N2):
    """ambient level-N vector of C^i -> ambient level-N2 vector (numerators times x_J^(N2-N))"""
    D = Cech(C.Z, C.m, N2) if not isinstance(N2, Cech) else N2
    out = []
    for c, J in enumerate(SUBSETS[i]):
        f = vec_poly(ambvec[c * C.amb[i]:(c + 1) * C.amb[i]], C.deg[i])
        e = [0] * 4
        for l in J: e[l] = D.N - C.N
        out.append(to_vec(poly_mul(f, {tuple(e): 1}), D.deg[i]) if f else np.zeros(D.amb[i], np.int64))
    return np.concatenate(out), D
def stable_reps(C, i, N2):
    """basis (I_Z coords at level N) of the image of H^i(C_N) in H^i(C_N2)"""
    Zc = nullspace(C.delta(i)) if i < 3 else np.eye(C.dim(3), dtype=np.int64)
    D = Cech(C.Z, C.m, N2)
    Bb = colspace(D.delta(i - 1)) if i > 0 else np.zeros((len(SUBSETS[i]) * D.amb[i], 0), np.int64)
    reps = []; cur = Bb; rb = rank(cur) if cur.shape[1] else 0
    for t in range(Zc.shape[1]):
        v, _ = lift_cochain(C, i, C.amb_vec(i, Zc[:, t]), D)
        test = np.concatenate([cur, v[:, None]], 1) if cur.shape[1] else v[:, None]
        rt = rank(test)
        if rt > rb: reps.append(Zc[:, t]); cur = test; rb = rt
    return (np.array(reps).T if reps else np.zeros((Zc.shape[0], 0), np.int64)), D, cur
def trace_fast(w, M):
    """trace of a normal-form 2-cocycle of O_S(-1): coefficient of x0^2 (x1 x2 x3)^(M-1) in w_(1,2,3)
    (Laurent expansion of 1/F in x0; only the l=0 face contributes because normal forms have x0-degree <= 2)"""
    return w.get((1, 2, 3), {}).get((2, M - 1, M - 1, M - 1), 0) % P
def tcontract(T, mats):
    """T[i0,i1,...] contracted on each axis with mats[a] (shape (dim_a, new_a)); stepwise mod P (no int64 overflow)"""
    out = np.array(T, np.int64) % P
    for ax, Mx in enumerate(mats):
        out = np.moveaxis(np.tensordot(out, np.array(Mx, np.int64) % P, axes=([ax], [0])) % P, -1, ax)
    return out % P
