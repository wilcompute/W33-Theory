r"""Pass 12883b -- Z3 action on the three family spaces and the quotient Yukawa couplings of the balanced Tian-Yau bundle.

g: x -> diag(1,1,w,w^2) x (same on y; p = x0y0+2x1y1+3x2y3+4x3y2 is invariant).  The line-sum representatives Z_i of pass 12883a
are not g-invariant, so the pull-back g^* : H^i(mH - Z) -> H^i(mH - g^{-1}Z) is transported back by the principal divisor
g^{-1}Z + div U = Z + div V (U, V products of binomial tritangent planes, found by integer programming):  class c -> the unique
class c' with V c' = U g^*c modulo coboundaries of the target complex.  nu1 tuples transform by s'_k -> w^{a_k} g^* s'_k
(a = (0,0,1,2); p-invariance).  Each 3x3 matrix is normalised so that M^3 = 1 (the remaining cube-root ambiguity is exactly the
choice of Z3-linearisation of L_i, i.e. the 9 equivariant structures with L1 L2 L3 = O).  Check: Y(M1.,M2.,M3.) = tau Y.
Output: the tensor in eigenbases; the quotient Yukawa for linearisation shifts (r1,r2,r3) is the (r1,r2,r3) entry."""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_pass12883_common import *
from explore_pass12883a_tianyau_yukawa_cech import run
CHI = [1, 1, W, W * W % P]
planes = sorted({t for L in LINES for t in L}); pl_lines = {t: [n for n, L in enumerate(LINES) if t in L] for t in planes}
INV = {perm[a]: a for a in range(27)}
TRANSPORT = {0: ({(0, 2, 0): 1}, {(1, 3, 0): 1}), 1: ({(0, 2, 1): 1}, {(1, 3, 2): 1}), 2: ({(1, 3, 1): 2}, {(0, 2, 1): 2})}
def pull(f):
    out = {}
    for e, c in f.items():
        s = c
        for l in range(4): s = s * pow(CHI[l], e[l], P) % P
        out[e] = s
    return out
def plane_poly(pl):
    out = {(0, 0, 0, 0): 1}; mult = {}; deg = 0
    for (i, j, a), m in pl.items():
        for _ in range(m):
            v = lin(i, j, a); f = {tuple(1 if t == q else 0 for t in range(4)): v[q] for q in range(4) if v[q]}
            out = poly_mul(out, f); deg += 1
            for n in pl_lines[(i, j, a)]: mult[n] = mult.get(n, 0) + 1
    return out, deg, mult
def zdict(Z):
    d = {}
    for n, m in Z: d[n] = d.get(n, 0) + m
    return d
def ztuple(d): return tuple(sorted((n, m) for n, m in d.items() if m))
def pull_cochain(c, N):
    out = {}
    for J, f in c.items():
        s = 1
        for l in J: s = s * pow(CHI[l], N, P) % P
        out[J] = {e: v * pow(s, P - 2, P) % P for e, v in pull(f).items()} if f else {}
    return out
def action_cech(C, i, reps, which):
    """matrix of g on H^i(C) in the basis reps (columns, I_Z coords)"""
    Upl, Vpl = TRANSPORT[which]
    U, u, mU = plane_poly(Upl); V, v, mV = plane_poly(Vpl); assert u == v
    z = zdict(C.Z); zp = {INV[n]: m for n, m in z.items()}
    T1 = dict(zp); [T1.__setitem__(n, T1.get(n, 0) + m) for n, m in mU.items()]
    T2 = dict(z); [T2.__setitem__(n, T2.get(n, 0) + m) for n, m in mV.items()]
    assert ztuple(T1) == ztuple(T2), 'transport divisor mismatch'
    T = Cech(ztuple(T1), C.m + u, C.N)
    cols = []
    for r in range(reps.shape[1]):
        cv = C.split(i, C.amb_vec(i, reps[:, r]))
        cols.append(np.concatenate([to_vec(scale(cv, V)[J], T.deg[i]) if cv[J] else np.zeros(T.amb[i], np.int64) for J in SUBSETS[i]]))
    A = np.array(cols).T
    if i > 0: A = np.concatenate([A, T.delta(i - 1)], 1)
    M = np.zeros((reps.shape[1], reps.shape[1]), np.int64)
    for r in range(reps.shape[1]):
        cv = C.split(i, C.amb_vec(i, reps[:, r]))
        gc = scale(pull_cochain(cv, C.N), U)
        rhs = np.concatenate([to_vec(gc[J], T.deg[i]) if gc.get(J) else np.zeros(T.amb[i], np.int64) for J in SUBSETS[i]])
        sol = solve(A, rhs); assert sol is not None, 'transport failed'
        M[:, r] = sol[:reps.shape[1]]
    return M
def action_nu1(S1, Z1):
    Upl, Vpl = TRANSPORT[0]
    U, u, _ = plane_poly(Upl); V, _, _ = plane_poly(Vpl)
    b1 = ideal_deg_gen(Z1, 2); Vb = mul_poly_mat(V, 2) @ b1 % P
    # basis tuples as 12-vectors in b1-coordinates
    def coords_tuple(tup):
        out = []
        for f in tup:
            x = solve(b1, to_vec(f, 2)); assert x is not None; out.append(x)
        return np.concatenate(out)
    Bm = np.array([coords_tuple(t) for t in S1]).T
    M = np.zeros((3, 3), np.int64)
    for r, tup in enumerate(S1):
        new = []
        for k, f in enumerate(tup):
            g = {e: c * CHI[k] % P for e, c in pull(f).items()}
            rhs = to_vec(poly_mul(g, U), 2 + u)
            x = solve(Vb, rhs); assert x is not None; new.append(x)
        M[:, r] = solve(Bm, np.concatenate(new))
    return M
def matpow(A, k):
    R = np.eye(A.shape[0], dtype=np.int64)
    for _ in range(k): R = R @ A % P
    return R
def cube_normalise(M):
    M3 = matpow(M, 3); c = int(M3[0, 0])
    assert np.array_equal(M3, c * np.eye(3, dtype=np.int64) % P), 'M^3 not scalar'
    r = next(x for x in range(1, P) if pow(x, 3, P) == c)        # one cube root (others differ by w)
    return M * pow(r, P - 2, P) % P
def eig_basis(M):
    cols = []; vals = []
    for lam in (1, W, W * W % P):
        Nn = nullspace((M - lam * np.eye(3, dtype=np.int64)) % P)
        for t in range(Nn.shape[1]): cols.append(Nn[:, t]); vals.append(lam)
    return np.array(cols).T, vals
def tri(Y, A, B, C):
    return np.einsum('abt,ai,bj,tk->ijk', Y, A, B, C) % P
if __name__ == '__main__':
    t0 = time.time()
    Y, out, ctx = run(int(os.environ.get("N12883", 2)))
    M1 = cube_normalise(action_nu1(ctx['S1'], ctx['Z'][0]))
    M2 = cube_normalise(action_cech(ctx['C2m'], 2, ctx['R2'], 1))
    M3 = cube_normalise(action_cech(ctx['C3'], 1, ctx['R3'], 2))
    Yg = tri(Y, M1, M2, M3)
    tau = next((Yg.flat[i] * pow(int(Y.flat[i]), P - 2, P) % P for i in range(27) if Y.flat[i]), None)
    inv_ok = bool(np.array_equal(Yg, tau * Y % P))
    E1, v1 = eig_basis(M1); E2, v2 = eig_basis(M2); E3, v3 = eig_basis(M3)
    lab = {1: 0, W: 1, W * W % P: 2}
    Ye = tri(Y, E1, E2, E3)
    entries = []
    for i in range(3):
        for j in range(3):
            for k in range(3):
                if Ye[i, j, k] % P: entries.append(((lab[v1[i]], lab[v2[j]], lab[v3[k]]), int(Ye[i, j, k])))
    res = dict(prime=P, tau=int(tau), tau_label=lab.get(int(tau)), invariant_up_to_tau=inv_ok,
               eigen_characters=[[lab[v] for v in v1], [lab[v] for v in v2], [lab[v] for v in v3]],
               nonzero_eigen_entries=entries, n_nonzero=len(entries),
               character_sums=sorted({(a + b + c) % 3 for (a, b, c), _ in entries}), time=round(time.time() - t0, 1))
    print(json.dumps(res, indent=1))
    json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12883b_z3_quotient_yukawa.json'), 'w'), indent=1)
