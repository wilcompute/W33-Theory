r"""Pass 12815e -- exact (rational) test: can an E8 root hypercharge with k_Y = 4/3 reproduce a full SM generation?
For every consistent index assignment of 12815b, the solutions form a rational affine space y = y0 + N t.  Deduplicate the
spaces, then decide exactly whether |y|^2 = 2/3 has a RATIONAL point (a hypercharge giving rational charges to all lattice
states must be rational): dimension 0 -> check equality; dimension 1 -> discriminant a rational square; dimension 2 ->
rational point on a conic (sympy diophantine on the homogenised ternary form)."""
import itertools, json, os
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); KT = (5, 6)  # control: k_Y = 5/3
idx = range(6); pairs = list(itertools.combinations(idx, 2)); triples = list(itertools.combinations(idx, 3))
def row(ids, s=1):
    r = [0] * 6
    for i in ids: r[i] = s
    return r
spaces = {}
for (b, c) in pairs:
    for (d_, e) in pairs:
        for t in triples:
            for (i, j) in itertools.permutations(idx, 2):
                for su, sd, sl in itertools.product((1, -1), repeat=3):
                    er = [0] * 6; er[i] += 1; er[j] -= 1
                    A = np.array([row([0]), row([b, c], su), row([d_, e], sd), row(t, sl), er, [1] * 6], float)
                    rhs = np.array([1 / 6, -2 / 3, 1 / 3, -1 / 2, 1.0, 0.0])
                    y, *_ = np.linalg.lstsq(A, rhs, rcond=None)
                    if np.max(np.abs(A @ y - rhs)) > 1e-9: continue
                    _, sv, Vt = np.linalg.svd(A); r = int((sv > 1e-9).sum()); Nb = Vt[r:]
                    P = Nb.T @ Nb if len(Nb) else np.zeros((6, 6))
                    key = (tuple(np.round(y, 7)), tuple(np.round(P, 7).ravel()))
                    if key not in spaces: spaces[key] = (A, rhs)
print("distinct affine spaces:", len(spaces))
found = []; checked = 0
tt = sp.symbols("t0 t1"); X, Yv, Z = sp.symbols("X Y Z", integer=True)
for key, (A, rhs) in spaces.items():
    As = sp.Matrix(A.astype(int)); bs = sp.Matrix([sp.Rational(1, 6), sp.Rational(-2, 3), sp.Rational(1, 3), sp.Rational(-1, 2), 1, 0])
    sol, params = As.gauss_jordan_solve(bs)
    params = list(params)
    y = sol.subs({p: 0 for p in params}) if params else sol
    if params:
        y = sol.subs({p: tt[k] for k, p in enumerate(params)})
    q = sp.expand(sum(v ** 2 for v in y) - sp.Rational(*KT))
    checked += 1
    nfree = len(params)
    if nfree == 0:
        if q == 0: found.append(("dim0", [str(v) for v in y]))
    elif nfree == 1:
        poly = sp.Poly(q, tt[0]); a, b_, c = [poly.coeff_monomial(tt[0] ** k) for k in (2, 1, 0)]
        disc = b_ ** 2 - 4 * a * c
        if disc >= 0 and sp.sqrt(disc).is_rational: found.append(("dim1", [str(v) for v in y], str(disc)))
    else:
        # homogenise: q(t0,t1) = 0 with t0 = X/Z, t1 = Y/Z
        H = sp.expand(q.subs({tt[0]: X / Z, tt[1]: Yv / Z}) * Z ** 2)
        H = sp.expand(H * sp.ilcm(*[sp.fraction(cf)[1] for cf in sp.Poly(H, X, Yv, Z).coeffs()]))
        try:
            sols = sp.diophantine(H)
        except Exception as ex:
            sols = {"error"}
        nontriv = [s for s in sols if s != "error" and any(sp.simplify(x) != 0 for x in s)]
        if nontriv: found.append(("dim2", [str(v) for v in y], str(list(nontriv)[0])))
res = dict(distinct_affine_spaces=len(spaces), checked=checked, rational_kY_4_3_solutions=len(found), examples=found[:5])
print(json.dumps(res, indent=1, default=str))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12815_e8_exact_control.json"), "w"), indent=1, default=str)
