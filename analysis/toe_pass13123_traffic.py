"""Pass 13123f: which slowing of light goes with which crowding of events?
Weak field in isotropic coordinates, d space dimensions: clock rate N=1-U, ruler factor A=1+g U (g = PPN gamma).  Coordinate speed of light c=N/A; events per coordinate volume rho = N A^d.
rho c = N^2 A^(d-1).  To first order: 1+((d-1)g-2)U, constant iff g=2/(d-1).  General relativity has g=1/(d-2).  Equal only for d=3.  Exact Schwarzschild, d=3: rho c=(1-x^2)^2, x=M/2r."""
import json, sympy as sp
U, g, x = sp.symbols("U g x"); d = sp.symbols("d", positive=True)
first = sp.simplify(sp.diff((1 - U)**2 * (1 + g * U)**(d - 1), U).subs(U, 0)); rule = sp.solve(first, g)[0]; dims = sp.solve(sp.Eq(rule, 1 / (d - 2)), d)
N, A = (1 - x) / (1 + x), (1 + x)**2; exact = sp.factor(sp.simplify(N**2 * A**2))
out = dict(first_order=str(first), gamma_rule=str(rule), dimensions_where_equal_to_GR=[int(v) for v in dims], schwarzschild_rho_c=str(exact), conformally_flat_gamma=-1, light_bending_factor_conformally_flat=0)
if __name__ == "__main__": json.dump(out, open("data/toe_pass13123_traffic.json", "w"), indent=1); print(out)
