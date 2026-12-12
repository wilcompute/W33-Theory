r"""Pass 12889a -- characteristic-zero proof of the jumping-locus factorisation (Fermat point), exact over Q(w).

H^0(Sx, a1-H) = quadrics vanishing on l10, l11, l13; H^0(Sx, a1) = cubics (mod F) vanishing on them; Phi(c): (s_j) -> sum c_ij x_i s_j.
Z3 action by plane transport (U = x0 + x2, V = x1 + x3; pass 12883b), tuple twist chi_j^{-1}; exact eigenspaces; the 4 maximal
minors of each 3x4 character block are factored over Q(sqrt(-3)).  Expected: c4 c5 (c3 - zeta c1), c4 c5 (c2 - zeta c0),
c4 (c0 c3 - c1 c2), c5 (c0 c3 - c1 c2) up to units."""
import json, os, itertools
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
s3 = sp.sqrt(-3); w = (-1 + s3) / 2
x = sp.symbols('x0:4'); X0, X1, X2, X3 = x
F = X0 ** 3 + X1 ** 3 + X2 ** 3 + X3 ** 3
LINES = []
for pairing in (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))):
    (i, j), (k, l) = pairing
    for a in range(3):
        for b in range(3): LINES.append(((i, j, a), (k, l, b)))
def mons(d): return [sp.Mul(*[x[t] ** e[t] for t in range(4)]) for e in itertools.product(range(d + 1), repeat=4) if sum(e) == d]
def nf(p):
    """normal form modulo F (x0^3 -> -(x1^3+x2^3+x3^3))"""
    p = sp.expand(p)
    while True:
        q = sp.expand(p.subs(X0 ** 3, -(X1 ** 3 + X2 ** 3 + X3 ** 3)))
        poly = sp.Poly(q, *x)
        if all(m[0] < 3 for m in poly.monoms()): return q
        # replace higher powers via substitution x0^k
        q2 = 0
        for m, cf in poly.terms():
            e0 = m[0]; rest = cf * X1 ** m[1] * X2 ** m[2] * X3 ** m[3]
            q2 += rest * X0 ** (e0 % 3) * (-(X1 ** 3 + X2 ** 3 + X3 ** 3)) ** (e0 // 3)
        p = sp.expand(q2)
        if all(mm[0] < 3 for mm in sp.Poly(p, *x).monoms()): return p
def normal_basis(d): return [m for m in mons(d) if sp.degree(m, X0) <= 2]
def vec(p, d):
    B = normal_basis(d); poly = sp.Poly(nf(p), *x)
    dct = dict(zip([sp.Poly(b, *x).monoms()[0] for b in B], range(len(B))))
    v = [0] * len(B)
    for m, cf in poly.terms(): v[dct[m]] += cf
    return sp.Matrix(v)
def line_param(n):
    (i, j, a), (k, l, b) = LINES[n]; s, u = sp.symbols('s u')
    sub = {x[j]: s, x[i]: -w ** a * s, x[l]: u, x[k]: -w ** b * u}
    return sub, s, u
def vanishing_space(d):
    B = normal_basis(d); rows = []
    for n in (10, 11, 13):
        sub, s, u = line_param(n)
        for bmono in [None]:
            pass
        cols = [sp.Poly(sp.expand(b.subs(sub, simultaneous=True)), s, u) for b in B]
        allm = sorted({m for c in cols for m in c.monoms()})
        for mm in allm:
            rows.append([sp.nsimplify(dict(c.terms()).get(mm, 0)) for c in cols])
    M = sp.Matrix(rows).applyfunc(lambda e: sp.expand(e))
    ns = M.nullspace(simplify=True)
    return [sp.expand(sum(sp.simplify(v[i]) * B[i] for i in range(len(B)))) for v in ns]
Q = vanishing_space(2); Cb = vanishing_space(3)
res = dict(h0_a1mH=len(Q), h0_a1=len(Cb))
Cmat = sp.Matrix.hstack(*[vec(c, 3) for c in Cb])
def coords3(p):
    sol = sp.Matrix(Cmat).gauss_jordan_solve(vec(p, 3))[0]
    return sp.Matrix([sp.simplify(e) for e in sol])
MONS = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 3), (3, 2)]
Xi = [[coords3(sp.expand(x[i] * q)) for q in Q] for i in range(4)]
Phi_m = []
for (i, j) in MONS:
    M = sp.zeros(9, 12)
    for qi in range(3): M[:, 3 * j + qi] = Xi[i][qi]
    Phi_m.append(M)
# Z3 action by transport, exactly
CHI = [1, 1, w, w ** 2]
gsub = {X0: X0, X1: X1, X2: w * X2, X3: w ** 2 * X3}
U = X0 + X2; V = X1 + X3
def act(p):
    num = sp.expand(U * p.subs(gsub, simultaneous=True))
    d = sp.Poly(p, *x).total_degree()
    B = normal_basis(d)
    M = sp.Matrix.hstack(*[vec(sp.expand(V * b), d + 1) for b in B])
    sol, params = M.gauss_jordan_solve(vec(num, d + 1))
    sol = sol.subs({p_: 0 for p_ in params})
    h = sp.expand(sum(sp.simplify(sol[i]) * B[i] for i in range(len(B))))
    assert sp.simplify(sp.Matrix(list(vec(sp.expand(V * h), d + 1) - vec(num, d + 1)))).is_zero_matrix, 'transport not exact'
    return h
Qmat = sp.Matrix.hstack(*[vec(q, 2) for q in Q])
def coords2(p): return sp.Matrix([sp.simplify(e) for e in Qmat.gauss_jordan_solve(vec(p, 2))[0]])
T2 = sp.Matrix.hstack(*[coords2(act(q)) for q in Q]); T3 = sp.Matrix.hstack(*[coords3(act(c)) for c in Cb])
A12 = sp.zeros(12, 12)
for j in range(4): A12[3 * j:3 * j + 3, 3 * j:3 * j + 3] = T2 / CHI[j]
A12 = A12.applyfunc(sp.simplify); T3 = T3.applyfunc(sp.simplify)
# equivariance up to scalar
c_test = [1, 2, 3, 5, 7, 11]
Pt = sum((ci * Pm for ci, Pm in zip(c_test, Phi_m)), sp.zeros(9, 12))
L = (Pt * A12).applyfunc(sp.simplify); R = (T3 * Pt).applyfunc(sp.simplify)
nz = next((i, j) for i in range(9) for j in range(12) if R[i, j] != 0)
lam = sp.simplify(L[nz] / R[nz])
res['equivariant_up_to_scalar'] = bool(all(sp.simplify(L[i, j] - lam * R[i, j]) == 0 for i in range(9) for j in range(12)))
A12n = (A12 / lam).applyfunc(sp.simplify)
c3 = sp.simplify((T3 ** 3)[0, 0])
r = sp.root(c3, 3)
T3n = (T3 / r).applyfunc(sp.simplify); A12n = (A12n / r).applyfunc(sp.simplify)
res['cube_identity'] = bool(sp.simplify(T3n ** 3 - sp.eye(9)).is_zero_matrix and sp.simplify(A12n ** 3 - sp.eye(12)).is_zero_matrix)
cs = sp.symbols('c0:6', real=True)   # polynomial identities on R^6 extend to C^6
blocks = []
for lamb in (1, w, w ** 2):
    Es = (A12n - lamb * sp.eye(12)).nullspace(simplify=True); Et = (T3n - lamb * sp.eye(9)).nullspace(simplify=True)
    EsM = sp.Matrix.hstack(*Es); EtM = sp.Matrix.hstack(*Et)
    Bm = sp.zeros(3, 4)
    for cm, Pm in zip(cs, Phi_m):
        Y = Pm * EsM
        Bm += cm * sp.Matrix.hstack(*[EtM.gauss_jordan_solve(Y[:, t])[0] for t in range(Y.shape[1])])
    Bm = Bm.applyfunc(lambda e: sp.nsimplify(sp.simplify(sp.expand_complex(e))))
    minors = [sp.factor(sp.nsimplify(sp.expand(sp.expand_complex(Bm[:, [q for q in range(4) if q != d]].det()))), extension=s3) for d in range(4)]
    blocks.append(dict(eigenvalue=str(sp.nsimplify(lamb)), dims=[len(Es), len(Et)], minors=[str(m) for m in minors]))
res['blocks'] = blocks
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12889a_exact_minor_factorisation.json'), 'w'), indent=1)
