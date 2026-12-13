"""Pass 12963 (Claude track): hypercharge-type flux on the flag manifold SU(3)/T^2 (parallel 5ee4dc8e4).
Twisted Dirac index of a line bundle of weight lam: ind(lam) = prod_{beta>0} (lam, beta)/(rho, beta)  [K^(1/2) = O(-rho); index is
topological, so the nearly-Kahler vs integrable almost-complex structure does not matter for A-hat].  Standard embedding: matter in
the cyclic-root line bundles alpha1, alpha2, -theta.  A flux mu (weight of T^2) coupling to a charge y gives
f(y) = sum_i ind(alpha_i + y mu).  Three families of every SM component require f(y) = f(0) at the five distinct hypercharges of a
27-family, hence f constant in y.  Solve for mu."""
import json, os
import sympy as sp
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# SU(3) in the simple-root basis with Cartan matrix inner products
C = sp.Matrix([[2, -1], [-1, 2]])
ip = lambda a, b: (sp.Matrix(a).T * C * sp.Matrix(b))[0]
a1, a2 = (1, 0), (0, 1); th = (1, 1); pos = [a1, a2, th]
rho = (1, 1)  # rho = a1 + a2 in root basis for SU(3)
ind = lambda lam: sp.prod([ip(lam, b) for b in pos]) / sp.prod([ip(rho, b) for b in pos])
cyc = [a1, a2, (-1, -1)]
base = [ind(l) for l in cyc]
y, m1, m2 = sp.symbols("y m1 m2")
f = sp.expand(sum(ind((l[0] + y * m1, l[1] + y * m2)) for l in cyc))
coeffs = sp.Poly(f, y).all_coeffs()
sol = sp.solve([c for c in coeffs[:-1]], [m1, m2], dict=True)
res = dict(cyclic_root_indices=[int(b) for b in base], total=int(sum(base)), f_y=str(f),
           y_coefficients=[str(c) for c in coeffs], nonzero_solutions=[{str(k): str(v) for k, v in s.items()} for s in sol])
# also: does any rational mu keep f(y) = f(0) at the five hypercharges (in units Y6 = 6Y: 1, -4, 2, -3, 6)?
Y6 = [1, -4, 2, -3, 6]
eqs = [sp.expand(f.subs(y, sp.Rational(v, 6)) - f.subs(y, 0)) for v in Y6]
sol2 = sp.solve(eqs, [m1, m2], dict=True)
res["solutions_at_SM_hypercharges"] = [{str(k): str(v) for k, v in s.items()} for s in sol2]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "toe_pass12963_flag_flux.json"), "w"), indent=1)
