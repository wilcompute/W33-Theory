"""Exact BCC nodal obstruction and a relative-geometric stability criterion."""
import sympy as s,itertools as it,json,numpy as np
from pathlib import Path
x,y,z=s.symbols('x y z',real=True);k=s.Matrix([x,y,z]);B=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
D=B.T*(B*k).applyfunc(s.sin)/4
target=s.Matrix([s.sin(x)*s.cos(y)*s.cos(z),s.cos(x)*s.sin(y)*s.cos(z),s.cos(x)*s.cos(y)*s.sin(z)])
assert all(s.trigsimp(s.expand_trig(a-b))==0 for a,b in zip(D,target))
# For cos all nonzero, zeros iff all sins zero. If exactly one cos=0,
# corresponding sin=±1 and its D component nonzero; >=2 cos=0 gives zero.
J=target.jacobian(k)
line=J.subs({x:s.pi/2,y:s.pi/2});assert line.rank()==2
cross=J.subs({x:s.pi/2,y:s.pi/2,z:s.pi/2});assert cross==s.zeros(3)
# Native BCC basis det4. Forward primitive difference has only reciprocal zero.
P=B[:3,:];assert abs(P.det())==4
# Four full directed differences, scalar graph Laplacian unique zero,
# whereas projecting to three vector components introduces common-phase zeros.
# B differences index 4 in BCC primitive lattice.
diff=s.Matrix([list(B[i,:]-B[0,:]) for i in range(1,4)])
assert abs(diff.det())==16
# Exact identity: projected forward derivative norm + discarded scalar norm
# equals total directed difference norm, using B B^T=4I-J.
assert B*B.T==4*s.eye(4)-s.ones(4)
# For x=e^(i b.k)-1, |B^T x/4|² + |sum x/4|² = sum |x|²/4.
# Positivity of full 4-channel Laplacian protects against extra zeros,
# but its extra scalar is not a spin-two gauge construction.
# Bimetric relative potential stability: common shear null, relative shear eigen2mu.
mu,A,C=s.symbols('mu A C',real=True);M=s.Matrix([[mu,-mu],[-mu,mu]])
assert M.eigenvals()=={0:1,2*mu:1}
out=dict(centered_BCC_derivative=[str(v) for v in target],nodal_set_reduced_cube='origin plus three lines with two coordinates pi/2 (meeting at pi/2,pi/2,pi/2)',generic_nodal_line_Jacobian_rank=2,intersection_Jacobian_rank=0,primitive_basis_determinant=4,projected_forward_common_phase_zero_index=4,
 full_forward_identity='||B^T d/4||²+|sum d/4|²=||d||²/4; full scalar Laplacian vanishes only at reciprocal lattice points',relative_shear_eigenvalues=['0','2*mu'],scope='Exact trigonometric BCC derivative obstruction: Ward comparator alone admits nodal lines. Retaining scalar exchange channel removes common-phase zeros in norm, not a derivation of a local gauge-invariant spin-two kinetic operator. Negative relative stiffness remains unstable.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_BCC_Ward_nodal_obstruction.json').write_text(json.dumps(out,indent=2))
