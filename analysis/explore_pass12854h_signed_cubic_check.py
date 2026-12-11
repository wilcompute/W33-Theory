r"""Pass 12854h -- signed check of the trinification mass spectra (cross-check with parallel 5a6d5f562).
E6 cubic in trinification variables: N = h (det A + det B + det C) - g tr(ABC), A,B,C 3x3.  Yukawa mass matrix for a Higgs
background X = Hessian of N at X.  (a) reproduce the parallel spectra: unit coordinate background (one entry of A) and A = I;
(b) the family-blind background A = B = C = J (all ones) with signs, versus the unsigned adjacency result of pass 12854e
(eigenspaces 1,2,12,6,6; masses 6g+4h, -3g+4h, h, 3g-2h, -3g-2h)."""
import json, os
import numpy as np
import sympy as sp
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
g, h = sp.symbols('g h')
As = sp.Matrix(3, 3, sp.symbols('a0:9')); Bs = sp.Matrix(3, 3, sp.symbols('b0:9')); Cs = sp.Matrix(3, 3, sp.symbols('c0:9'))
vars_ = list(As) + list(Bs) + list(Cs)
N = h * (As.det() + Bs.det() + Cs.det()) - g * (As * Bs * Cs).trace()
H = sp.hessian(N, vars_)
def spectrum(sub, gv=1, hv=1):
    M = np.array(H.subs(sub).subs({g: gv, h: hv}).tolist(), dtype=float)
    w = np.round(np.linalg.eigvalsh(M), 6)
    from collections import Counter
    return sorted(Counter(w).items())
zero = {v: 0 for v in vars_}
res = {}
s = dict(zero); s[As[0, 0]] = 1
res['unit_coordinate_A11'] = [(float(k), v) for k, v in spectrum(s)]
s = dict(zero); s.update({As[i, i]: 1 for i in range(3)})
res['A_identity'] = [(float(k), v) for k, v in spectrum(s)]
res['A_identity_mass_squared'] = sorted({round(float(k) ** 2, 6) for k, v in spectrum(s)})
s = {v: 1 for v in vars_}
res['family_blind_signed_g=h'] = [(float(k), v) for k, v in spectrum(s)]
for hv in (0.75, 0.5, 2.0):
    res['family_blind_signed_h/g=%g' % hv] = [(float(k), v) for k, v in spectrum(s, 1, hv)]
print(json.dumps(res, indent=1))
json.dump(res, open(os.path.join(ROOT, 'data', 'explore_pass12854h_signed_cubic_check.json'), 'w'), indent=1)
