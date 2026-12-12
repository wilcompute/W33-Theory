r"""Pass 12890a (step 5; extends 12888b) -- the one genuinely different model: triple 5 (no certified mirror).  Its x<->y mirror
{(a1|-H), (a2|H), (a3|0)} with a1 = (-2,-3,-1), a2 = (1,0,2), a3 = (1,3,-1) (invariant coordinates) lives on the transposed
threefold X' of the same family and has the Koszul pattern of pass 12883a, so the same Cech/Massey engine applies.
Steps: lift classes to Z^{1,6}; ILP for line-sum representatives a1 = m1 H - Z1, a2 = m2 H - Z2, a3 = m3 H - Z3 with
Z1+Z2+Z3 = div(product of binomial planes); cohomology checks; cover Yukawa tensor; Levi-Civita test (slice determinants,
support, cyclic ratio)."""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_pass12883_common import *
from scipy.optimize import milp, LinearConstraint, Bounds
coords = {1: [-2, -3, -1], 2: [1, 0, 2], 3: [1, 3, -1]}
a = {i: np.rint(Kx @ np.array(c)).astype(int) for i, c in coords.items()}
assert not sum(a.values()).any()
planes = sorted({t for L in LINES for t in L}); pl_lines = {t: [n for n, L in enumerate(LINES) if t in L] for t in planes}
nP = len(planes); nv = 81 + nP + 3
A = []; lb = []; ub = []
for i in (1, 2, 3):
    for r in range(7):
        row = np.zeros(nv); row[(i - 1) * 27:i * 27] = cls[:, r]; row[81 + nP + i - 1] = -Hcls[r]; A.append(row); lb.append(-a[i][r]); ub.append(-a[i][r])
for n in range(27):
    row = np.zeros(nv)
    for i in range(3): row[i * 27 + n] = 1
    for k, t in enumerate(planes):
        if n in pl_lines[t]: row[81 + k] -= 1
    A.append(row); lb.append(0); ub.append(0)
c = np.zeros(nv); c[81 + nP:] = 1; c[:81] = 0.01
bl = np.zeros(nv); bu = np.full(nv, 2.); bu[81:81 + nP] = 6; bl[81 + nP:] = -10; bu[81 + nP:] = 10
r = milp(c, constraints=LinearConstraint(np.array(A), lb, ub), integrality=np.ones(nv), bounds=Bounds(bl, bu))
assert r.status == 0, 'no representative'
x = np.rint(r.x).astype(int)
Z = {i: tuple((n, int(x[(i - 1) * 27 + n])) for n in range(27) if x[(i - 1) * 27 + n]) for i in (1, 2, 3)}
m = {i: int(x[81 + nP + i - 1]) for i in (1, 2, 3)}
Gpl = {planes[k]: int(x[81 + k]) for k in range(nP) if x[81 + k]}
res = dict(prime=P, a7={i: a[i].tolist() for i in a}, Z={i: Z[i] for i in Z}, m=m, G_planes={str(k): v for k, v in Gpl.items()})
G = {(0, 0, 0, 0): 1}; degG = 0
for (i, j, aa), mult in Gpl.items():
    for _ in range(mult):
        G = poly_mul(G, {tuple(1 if t == i else 0 for t in range(4)): 1, tuple(1 if t == j else 0 for t in range(4)): pow(W, aa, P)}); degG += 1
# ---- the 12883a engine with these representatives ----
N = 2
b1 = ideal_deg_gen(Z[1], m[1] - 1); res['h0_a1mH'] = int(b1.shape[1]); res['h0_a1'] = int(ideal_deg_gen(Z[1], m[1]).shape[1])
blocks = []
for k in range(4):
    e = [0] * 4; e[k] = 1; blocks.append(mulmono_mat(m[1] - 1, tuple(e)) @ b1 % P)
Kt = nullspace(np.concatenate(blocks, 1)); res['nu1_dim'] = int(Kt.shape[1])
nb = b1.shape[1]
S1 = [[vec_poly(b1 @ Kt[nb * k:nb * k + nb, t] % P, m[1] - 1) for k in range(4)] for t in range(Kt.shape[1])]
C2m = Cech(Z[2], m[2] - 1, 3); R2, _, _ = stable_reps(C2m, 2, 5); res['nu2_dim'] = int(R2.shape[1])
C2 = Cech(Z[2], m[2], 5); D2 = C2.delta(1)
C3 = Cech(Z[3], m[3], N); R3, _, _ = stable_reps(C3, 1, N + 2); res['nu3_dim'] = int(R3.shape[1])
thetas = [C3.split(1, C3.amb_vec(1, R3[:, t])) for t in range(R3.shape[1])]
Y = np.zeros((len(S1), R2.shape[1], R3.shape[1]), np.int64)
for bb in range(R2.shape[1]):
    cc = C2m.split(2, C2m.amb_vec(2, R2[:, bb]))
    E = []
    for k in range(4):
        e = [0] * 4; e[k] = 1; xc = {}
        for J, f in cc.items():
            lift = [0] * 4
            for l in J: lift[l] = C2.N - C2m.N
            xc[J] = poly_mul(poly_mul(f, {tuple(e): 1}), {tuple(lift): 1}) if f else {}
        rhs = np.concatenate([to_vec(xc[J], C2.deg[2]) if xc[J] else np.zeros(C2.amb[2], np.int64) for J in SUBSETS[2]])
        sol = solve(D2, rhs); assert sol is not None, 'x_k phi not exact'
        E.append(C2.split(1, C2.amb_vec(1, sol)))
    for aa_ in range(len(S1)):
        Bc = {}
        for k in range(4): Bc = add(Bc, scale(E[k], S1[aa_][k]))
        for t, th in enumerate(thetas):
            prod, M = cup(Bc, C2.N, 1, th, N, 1)
            wq = {J: divide(f, G, degG) if f else {} for J, f in prod.items()}
            Y[aa_, bb, t] = trace_fast(wq, M)
res['nonzero'] = int((Y % P != 0).sum())
res['flattening_ranks'] = [rank(Y.reshape(Y.shape[0], -1)), rank(Y.transpose(1, 0, 2).reshape(Y.shape[1], -1)), rank(Y.transpose(2, 0, 1).reshape(Y.shape[2], -1))]
# Levi-Civita test: all three slice-determinant cubics vanish identically (evaluate at random points)
def det3(Mx):
    return int((Mx[0, 0] * (Mx[1, 1] * Mx[2, 2] - Mx[1, 2] * Mx[2, 1]) - Mx[0, 1] * (Mx[1, 0] * Mx[2, 2] - Mx[1, 2] * Mx[2, 0]) + Mx[0, 2] * (Mx[1, 0] * Mx[2, 1] - Mx[1, 1] * Mx[2, 0])) % P)
rng = np.random.default_rng(1)
slice_zero = []
for ax in range(3):
    vals = []
    for _ in range(12):
        wv = rng.integers(0, P, 3)
        Mx = np.tensordot(Y, wv, axes=([ax], [0])) % P
        vals.append(det3(Mx))
    slice_zero.append(all(v == 0 for v in vals))
res['all_slice_determinants_vanish'] = slice_zero
res['levi_civita_class'] = bool(all(slice_zero) and res['flattening_ranks'] == [3, 3, 3])
units = {(s * 3 * pow(W, k, P)) % P for s in (1, -1) for k in range(3)}
res['entries_are_pm3w^k'] = bool(all(int(v) in units for v in Y.flatten() if v % P))

# ===== pass 12890a: equivariant structure of triple 5 =====
from scipy.optimize import milp as _milp, LinearConstraint as _LC, Bounds as _B
INV = {perm[a_]: a_ for a_ in range(27)}
PL = np.zeros((27, nP))
for k, t in enumerate(planes):
    for n in pl_lines[t]: PL[n, k] = 1
def transport_for(Zt):
    z = np.zeros(27); zp = np.zeros(27)
    for n, mu in Zt: z[n] += mu; zp[INV[n]] += mu
    A_ = np.concatenate([PL, -PL], 1)
    r_ = _milp(np.ones(2 * nP), constraints=_LC(A_, z - zp, z - zp), integrality=np.ones(2 * nP), bounds=_B(0, 6))
    assert r_.status == 0
    xx = np.rint(r_.x).astype(int)
    return {planes[k]: int(xx[k]) for k in range(nP) if xx[k]}, {planes[k]: int(xx[nP + k]) for k in range(nP) if xx[nP + k]}
CHI = [1, 1, W, W * W % P]
def pull(f):
    out = {}
    for e_, c_ in f.items():
        s_ = c_
        for l in range(4): s_ = s_ * pow(CHI[l], e_[l], P) % P
        out[e_] = s_
    return out
def plane_poly(pl):
    out = {(0, 0, 0, 0): 1}; deg = 0; mult = {}
    for (i, j, aa), mm in pl.items():
        for _ in range(mm):
            v = lin(i, j, aa); out = poly_mul(out, {tuple(1 if t == q else 0 for t in range(4)): v[q] for q in range(4) if v[q]}); deg += 1
            for n in pl_lines[(i, j, aa)]: mult[n] = mult.get(n, 0) + 1
    return out, deg, mult
def zt(d_): return tuple(sorted((n, mm) for n, mm in d_.items() if mm))
def action_on(C, i, reps, Zt, N2):
    Upl, Vpl = transport_for(Zt)
    Up, u, mU = plane_poly(Upl); Vp, v, mV = plane_poly(Vpl)
    z = dict(Zt); T1 = {INV[n]: mm for n, mm in z.items()}
    for n, mm in mU.items(): T1[n] = T1.get(n, 0) + mm
    T = Cech(zt(T1), C.m + u, N2)
    def lift_scale(cv, f):
        out = []
        for J in SUBSETS[i]:
            g_ = cv.get(J, {})
            if g_:
                e_ = [0] * 4
                for l in J: e_[l] = N2 - C.N
                out.append(to_vec(poly_mul(poly_mul(g_, f), {tuple(e_): 1}), T.deg[i]))
            else: out.append(np.zeros(T.amb[i], np.int64))
        return np.concatenate(out)
    cols = [lift_scale(C.split(i, C.amb_vec(i, reps[:, r_])), Vp) for r_ in range(reps.shape[1])]
    Aug = np.array(cols).T
    if i > 0: Aug = np.concatenate([Aug, T.delta(i - 1)], 1)
    M = np.zeros((reps.shape[1], reps.shape[1]), np.int64)
    for r_ in range(reps.shape[1]):
        cv = C.split(i, C.amb_vec(i, reps[:, r_])); gc = {}
        for J, f in cv.items():
            s_ = 1
            for l in J: s_ = s_ * pow(CHI[l], C.N, P) % P
            gc[J] = {e_: vv * pow(s_, P - 2, P) % P for e_, vv in pull(f).items()} if f else {}
        sol_ = solve(Aug, lift_scale(gc, Up)); assert sol_ is not None, 'transport failed'
        M[:, r_] = sol_[:reps.shape[1]]
    return M
def action_nu1_t5():
    Upl, Vpl = transport_for(Z[1])
    Up, u, _ = plane_poly(Upl); Vp, _, _ = plane_poly(Vpl)
    d1 = m[1] - 1; bb1 = ideal_deg_gen(Z[1], d1); Vb = mul_poly_mat(Vp, d1) @ bb1 % P
    def coords_tuple(tup): return np.concatenate([solve(bb1, to_vec(f, d1)) for f in tup])
    Bm = np.array([coords_tuple(t) for t in S1]).T
    M = np.zeros((3, 3), np.int64)
    for r_, tup in enumerate(S1):
        new = []
        for k, f in enumerate(tup):
            g_ = {e_: c_ * CHI[k] % P for e_, c_ in pull(f).items()}
            new.append(solve(Vb, to_vec(poly_mul(g_, Up), d1 + u)))
        M[:, r_] = solve(Bm, np.concatenate(new))
    return M
def matpow(A_, k):
    R_ = np.eye(A_.shape[0], dtype=np.int64)
    for _ in range(k): R_ = R_ @ A_ % P
    return R_
def cube_normalise(M):
    M3 = matpow(M, 3); c_ = int(M3[0, 0]); assert np.array_equal(M3, c_ * np.eye(M.shape[0], dtype=np.int64) % P)
    r_ = next(xx for xx in range(1, P) if pow(xx, 3, P) == c_); return M * pow(r_, P - 2, P) % P
M1 = cube_normalise(action_nu1_t5()); M2 = cube_normalise(action_on(C2m, 2, R2, Z[2], 5)); M3 = cube_normalise(action_on(C3, 1, R3, Z[3], N + 2))
Yg = tcontract(Y, [M1, M2, M3])
nzi = tuple(np.argwhere(Y % P)[0]); tau_v = int(Yg[nzi]) * pow(int(Y[nzi]), P - 2, P) % P
res['invariant_up_to_scalar'] = bool(np.array_equal(Yg, tau_v * Y % P))
# eps-frame: find permutations pb, pc and diagonal scalings mapping Y to eps, then transport actions
def eps_(a_, b_, c_):
    if len({a_, b_, c_}) < 3: return 0
    return 1 if (a_, b_, c_) in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else P - 1
found = None
for pb in itertools.permutations(range(3)):
    for pc in itertools.permutations(range(3)):
        Tm = {(a_, pb[b_], pc[c_]): int(Y[a_, b_, c_]) for a_ in range(3) for b_ in range(3) for c_ in range(3) if Y[a_, b_, c_] % P}
        if sorted(Tm) == sorted(itertools.permutations(range(3))): found = (pb, pc, Tm); break
    if found: break
pb, pc, Tm = found
d2 = {0: 1}; d3 = {}
for _ in range(6):
    for (a_, b_, c_), v_ in Tm.items():
        if b_ in d2 and c_ not in d3: d3[c_] = eps_(a_, b_, c_) * pow(v_ * d2[b_] % P, P - 2, P) % P
        if c_ in d3 and b_ not in d2: d2[b_] = eps_(a_, b_, c_) * pow(v_ * d3[c_] % P, P - 2, P) % P
res['eps_scalings_consistent'] = all((v_ * d2[b_] * d3[c_] - eps_(a_, b_, c_)) % P == 0 for (a_, b_, c_), v_ in Tm.items())
S2m = np.zeros((3, 3), np.int64); S3m = np.zeros((3, 3), np.int64)
for b_ in range(3): S2m[b_, pb[b_]] = d2[pb[b_]]
for c_ in range(3): S3m[c_, pc[c_]] = d3[pc[c_]]
def inv3(Mx):
    R_, _ = rref(np.concatenate([Mx % P, np.eye(3, dtype=np.int64)], 1)); return R_[:, 3:]
Ms = [M1 % P, inv3(S2m) @ M2 @ S2m % P, inv3(S3m) @ M3 @ S3m % P]
def prop(A_, B_):
    i_ = tuple(np.argwhere(B_ % P)[0]); lam = int(A_[i_]) * pow(int(B_[i_]), P - 2, P) % P
    return bool(np.array_equal(A_ % P, lam * B_ % P))
res['actions_proportional_to_common_matrix'] = [prop(Ms[0], Ms[1]), prop(Ms[0], Ms[2])]
res['common_matrix_monomial'] = bool(all((Ms[0][r_] != 0).sum() == 1 for r_ in range(3)))
res['common_matrix_cube_identity'] = bool(np.array_equal(matpow(Ms[0], 3), np.eye(3, dtype=np.int64)))
# class-A texture invariant r in eigenbases (Fourier of eps): eigen support and cyclic ratio
lab = {1: 0, W: 1, W * W % P: 2}
def eig(Mx):
    cols, labs = [], []
    for lab_, lam in enumerate((1, W, W * W % P)):
        Nn = nullspace((Mx - lam * np.eye(3, dtype=np.int64)) % P)
        for t in range(Nn.shape[1]): cols.append(Nn[:, t]); labs.append(lab_)
    return np.array(cols).T, labs
E1, l1 = eig(M1); E2, l2 = eig(M2); E3, l3 = eig(M3)
Ye = tcontract(Y, [E1, E2, E3])
res['eigen_support'] = sorted((l1[i], l2[j], l3[k]) for i in range(3) for j in range(3) for k in range(3) if Ye[i, j, k] % P)
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', f'explore_pass12890a_triple5_equivariant_p{P}.json'), 'w'), indent=1, default=str)
