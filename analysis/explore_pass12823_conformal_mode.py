r"""Pass 12823b -- why BOTH linearised-gravity constraints must be exact in a finite (link) realisation.
Operators of the exact constraint-preserving lattice dynamics (parallel 9fce9fc63), momentum symbol p, q = p.p:
   K(pi) = pi - I tr(pi)/2 ,   D(h) = q h - p(hp)^T - (hp)p^T + pp^T tr h + I (p^T h p - q tr h),
   H = 1/2 <pi, K pi> + 1/2 <h, D h>,  momentum constraint pi p = 0 (electric, link Gauss law),
   Hamiltonian constraint C:h = 0, C = q I - p p^T (magnetic / metric side).
With only the momentum constraint exact the gauge-inequivalent sector is TT (2 modes) + scalar h = phi P_perp,
pi = psi P_perp (P_perp = I - pp^T/q).  Check symbolically: scalar has zero kinetic term and negative potential; a finite
penalty lambda/2 (C:h)^2 leaves it negative for q < 1/(2 lambda) (infrared instability for every finite lambda).
"""
import json, os
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
p1, p2, p3, phi, psi, lam = sp.symbols("p1 p2 p3 phi psi lambda", real=True)
p = sp.Matrix([p1, p2, p3]); q = (p.T * p)[0]; I = sp.eye(3)
def K(pi): return pi - I * pi.trace() / 2
def D(h): return q * h - p * (h * p).T - (h * p) * p.T + p * p.T * h.trace() + I * ((p.T * h * p)[0] - q * h.trace())
ip = lambda A, B: sp.simplify((A.T * B).trace())
Pp = I - p * p.T / q
C = q * I - p * p.T
res = {}
res["kinetic_scalar"] = str(sp.simplify(ip(psi * Pp, K(psi * Pp)) / 2))
res["potential_scalar"] = str(sp.simplify(ip(phi * Pp, D(phi * Pp)) / 2))
res["C_dot_h_scalar"] = str(sp.simplify(ip(C, phi * Pp)))
pen = sp.simplify(ip(phi * Pp, D(phi * Pp)) / 2 + lam / 2 * ip(C, phi * Pp) ** 2)
res["scalar_energy_with_penalty"] = str(sp.factor(pen))
# TT check: a TT tensor along p=(0,0,k): h = e+ ; K gives +, D gives -q h (positive energy with sign convention D -> -Laplacian?)
k = sp.symbols("k", positive=True)
pz = {p1: 0, p2: 0, p3: k}
eplus = sp.Matrix([[1, 0, 0], [0, -1, 0], [0, 0, 0]])
res["TT_kinetic"] = str(sp.simplify((ip(eplus, K(eplus)) / 2).subs(pz)))
res["TT_potential"] = str(sp.simplify((ip(eplus, D(eplus)) / 2).subs(pz)))
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, "data", "explore_pass12823_conformal_mode.json"), "w"), indent=1)
