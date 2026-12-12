r"""Pass 12893a (audit: direct Yukawa for any balanced triple in the pattern (a1|-H),(a2|H),(a3|0)) -- the one genuinely different model: triple 5 (no certified mirror).  Its x<->y mirror
{(a1|-H), (a2|H), (a3|0)} with a1 = (-2,-3,-1), a2 = (1,0,2), a3 = (1,3,-1) (invariant coordinates) lives on the transposed
threefold X' of the same family and has the Koszul pattern of pass 12883a, so the same Cech/Massey engine applies.
Steps: lift classes to Z^{1,6}; ILP for line-sum representatives a1 = m1 H - Z1, a2 = m2 H - Z2, a3 = m3 H - Z3 with
Z1+Z2+Z3 = div(product of binomial planes); cohomology checks; cover Yukawa tensor; Levi-Civita test (slice determinants,
support, cyclic ratio)."""
import sys, os, json, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from explore_pass12883_common import *
from scipy.optimize import milp, LinearConstraint, Bounds
coords = json.loads(os.environ.get('TRIPLE_COORDS', '{"1": [-2, -3, -1], "2": [1, 0, 2], "3": [1, 3, -1]}'))
coords = {int(k): v for k, v in coords.items()}
TAG = os.environ.get('TRIPLE_TAG', 'triple5')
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
bl = np.zeros(nv); bu = np.full(nv, float(os.environ.get('MAXMULT', 2))); bu[81:81 + nP] = 6; bl[81 + nP:] = -10; bu[81 + nP:] = 10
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
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, 'data', f'explore_pass12893a_{TAG}_yukawa_p{P}.json'), 'w'), indent=1, default=str)
