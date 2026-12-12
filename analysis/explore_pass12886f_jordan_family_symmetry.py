r"""Pass 12886f (outside-the-box O1) -- the holomorphic Yukawa symmetry is SL3(bundle) x SL3(emergent): the cubic Jordan tower.

The family cubic f0 = det[u|v|w] (9 variables = three family triplets) is the norm of the cubic Jordan algebra M3(C), the complex
member of the tower R, C, H, O -> dims 6, 9, 15, 27 whose octonionic member is E6's own 27^3 cubic (Freudenthal; Baez
math/0411104 / Landsberg-Manivel).  Structure group of M3(C): SL3 x SL3 acting X -> A X B.
Checks (exact, rational arithmetic in the eps-frame where f0 = det):
 (1) stabiliser Lie algebra {M in gl9 : M . f0 = 0} has dim 16, splits into two commuting sl3's;
 (2) RIGHT factor (column operations) mixes the three families; its Cartan = diag(t1,t2,t3), t1+t2+t3 = 0, acting by
     family-wise scaling = exactly the U(1)^2 charges of S(U(1)^3) in the bundle structure group (so the right SL3 is the
     complexified bundle SU(3), as Lambda^3 V = O demands);
 (3) LEFT factor acts by the same 3x3 matrix on every family (block diagonal (A,A,A)) and contains the geometric Z3 shift.
So: gauge cubic = det over the octonions (E6), family cubic = det over C (SL3 x SL3)."""
import json, os, itertools
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
x = sp.symbols('x0:9')                                      # x[3*f + r]: family f (column), row r
Xm = sp.Matrix(3, 3, lambda r, f: x[3 * f + r])
f0 = sp.expand(Xm.det())
Ms = sp.symbols('m0:81'); M = sp.Matrix(9, 9, Ms)
act = sp.expand(sum((M * sp.Matrix(x))[k] * sp.diff(f0, x[k]) for k in range(9)))
eqs = sp.Poly(act, *x).coeffs()
sol = sp.linsolve(eqs, Ms)
(gen,) = sol
free = sorted(set().union(*[e.free_symbols for e in gen]) & set(Ms), key=lambda s: Ms.index(s))
basis = []
for fs in free:
    sub = {s: (1 if s == fs else 0) for s in free}
    basis.append(sp.Matrix(9, 9, [e.subs(sub) for e in gen]))
res = dict(stabiliser_dim=len(basis))
# left: block-diagonal (A,A,A) with tr A = 0 ; right: kron(B^T, I3) with tr B = 0
def left(A): return sp.diag(A, A, A)
def right(B):
    R = sp.zeros(9, 9)
    for f in range(3):
        for g in range(3):
            for r in range(3): R[3 * f + r, 3 * g + r] = B[g, f]
    return R
E = lambda i, j: sp.Matrix(3, 3, lambda a, b: 1 if (a, b) == (i, j) else 0)
sl3 = [E(i, j) for i in range(3) for j in range(3) if i != j] + [E(0, 0) - E(1, 1), E(1, 1) - E(2, 2)]
span = sp.Matrix([list(b) for b in basis]).T
def in_stab(Mx): return sp.Matrix.hstack(span, sp.Matrix(list(Mx))).rank() == span.rank()
res['left_sl3_in_stabiliser'] = all(in_stab(left(A)) for A in sl3)
res['right_sl3_in_stabiliser'] = all(in_stab(right(B)) for B in sl3)
res['left_right_commute'] = all((left(A) * right(B) - right(B) * left(A)).is_zero_matrix for A in sl3 for B in sl3)
LR = sp.Matrix([list(left(A)) for A in sl3] + [list(right(B)) for B in sl3]).T
res['left_plus_right_span_dim'] = int(LR.rank())
# U(1)^2 family charges = right Cartan: scaling family f by t_f, sum t = 0
res['family_scalings_are_right_cartan'] = all(in_stab(right(sp.diag(*t))) for t in ((1, -1, 0), (0, 1, -1)))
# geometric Z3 (signed shift A of 12884h) acts on the left: (A,A,A) preserves det (det A = 1)
A = sp.Matrix([[0, 0, 1], [-1, 0, 0], [0, -1, 0]])
xs = sp.Matrix(x); f_shift = sp.expand(f0.subs(dict(zip(x, list(left(A) * xs))), simultaneous=True))
res['geometric_Z3_preserves_det_on_left'] = bool(sp.simplify(f_shift - f0) == 0)
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12886f_jordan_family_symmetry.json'), 'w'), indent=1)
