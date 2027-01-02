"""Pass 13205 K: could a diagonal symmetry explain why a term of F is small?  a symmetry multiplies z_i by a phase.  the other terms must all get the same phase, and the small term a different one.
 exact: integer Smith form of the differences of exponents.  rank 4 = no continuous symmetry besides the common phase;  then all discrete ones are listed through the finite group of the lattice quotient."""
import json
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form
from toe_pass13204_charm import FIX, OPT
N = ["z2z4^3", "z2^2z5^2", "z1z3z5^2", "z5^4", "z4^3z5", "z3z4z5^2", "z2z5^3"]; A = [list(m) for m in FIX + OPT]
def lattice(keep): b = A[keep[0]]; return Matrix([[x - y for x, y in zip(A[i], b)] for i in keep[1:]])
def order(M): s = smith_normal_form(M, domain=ZZ); d = [abs(s[i, i]) for i in range(min(s.shape)) if s[i, i]]; o = 1; [o := o * x for x in d]; return len(d), int(o), [int(x) for x in d]
o = {}
for name, small in (("p", [1]), ("q: the five others small", [0, 1, 3, 4, 6]), ("one knob", [0, 1, 2])):
    keep = [i for i in range(7) if i not in small]; r, n, d = order(lattice(keep)); R = {}
    for j in small: r2, n2, _ = order(lattice(keep + [j])); R[N[j]] = dict(rank=[r, r2], forbidden_by_discrete=bool(r == r2 and n2 < n), forbidden_by_continuous=r2 > r)
    o[name] = dict(rank=r, torsion=d, terms=R); print(name, o[name])
json.dump(o, open("../data/toe_pass13205_charges.json", "w"), indent=1)
