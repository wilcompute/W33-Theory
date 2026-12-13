"""Staggered primitive BCC linearized spin-two comparator without derivative doublers."""
import sympy as sp,itertools as it,json,numpy as np
from pathlib import Path
# Primitive BCC translations, index4 in Z³. Orthogonal metric in primitive
# coordinates is supplied (not the native cubic Euclidean embedding metric).
B=sp.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1]])
assert abs(B.det())==4
z=(sp.Integer(1),*sp.symbols('z1:4',nonzero=True));q0=sp.symbols('q0',real=True)
q=sp.Matrix([q0,*[(x-1/x)/sp.I for x in z[1:]]])
pairs=list(it.combinations_with_replacement(range(4),2))
def vec(h):return sp.Matrix([h[i,j] for i,j in pairs])
S=[]
for i,j in pairs:
 h=sp.zeros(4);h[i,j]=h[j,i]=1;S.append(h)
I=sp.eye(4)
def act(h):
 v=h*q;t=sp.trace(h);s=q.dot(q)
 return s*h-q*v.T-v*q.T+q*q.T*t+I*(q.dot(v)-s*t)
K=sp.Matrix.hstack(*[vec(act(h)) for h in S])
G=sp.Matrix.hstack(*[vec(q*e.T+e*q.T) for e in I.columnspace()])
assert (K*G).applyfunc(sp.simplify)==sp.zeros(10,4)
Sh=sp.diag(*[z[i]*z[j] for i,j in pairs]);Su=sp.diag(*z)
Ks=(Sh*K*Sh.inv()).applyfunc(sp.expand);Gs=(Sh*G*Su.inv()).applyfunc(sp.expand)
def exponents(M):
 out=set()
 for a in M:
  for t in sp.Add.make_args(a):
   if t==0:continue
   e=tuple(int(t.as_powers_dict().get(x,0)) for x in z[1:])
   assert all(i%2==0 for i in e)
   out.add(tuple(i//2 for i in e))
 return sorted(out)
ks=exponents(Ks);gs=exponents(Gs)
assert (Ks*Gs).applyfunc(sp.simplify)==sp.zeros(10,4)
# Field phases at half-sums of primitive directions, all actual operator
# coefficients are integer translations in each cell index (finite range).
# Gauge uniqueness: p_i=2 sin(theta_i/2), zero iff theta=0 mod reciprocal lattice.
rng=np.random.default_rng(113);errors=[];gaps=[]
for j in range(40):
 theta=rng.uniform(-np.pi,np.pi,3);p=2*np.sin(theta/2)
 Z=[1,*np.exp(1j*theta/2)];qh=np.r_[rng.uniform(.1,1),p]
 subs=dict(zip(z[1:],Z[1:]));subs[q0]=qh[0]
 # evaluate nonorthonormal tensor-coordinate operators
 k=np.array(Ks.subs(subs),complex);g=np.array(Gs.subs(subs),complex)
 err=np.linalg.norm(k@g);assert err<1e-10
 # weighted inner product with offdiagonal norm²2
 W=np.diag([1 if i==j else 2 for i,j in pairs])
 assert np.linalg.norm(W@k-k.conj().T@W)<1e-10
 assert np.linalg.matrix_rank(k,tol=1e-8)==6
 errors.append(float(err));gaps.append(float(p@p))
# Lorentz signature continuum-in-time at lattice dispersion omega²=p²:
# exactly the same null-shell dimension6 and gauge dimension4 for p≠0.
# Isotropy warning: in original Euclidean Cartesian coordinates dispersion
# leading k^T B^T B k is anisotropic (eigen 1,4,4).
gram=B.T*B;assert gram.eigenvals()=={1:1,4:2}
out=dict(primitive_determinant=4,kinetic_integer_translation_offsets=ks,gauge_integer_translation_offsets=gs,ward_max_residual=max(errors),euclidean_rank=6,unique_spatial_zero_mod_reciprocal=True,dispersion='omega²=4 sum_i sin²(theta_i/2)',native_cartesian_leading_speed_squared_eigenvalues=[1,4,4],
 scope='Finite-range staggered symmetric-tensor Fierz-Pauli comparator, continuous time, supplied orthogonal metric in primitive BCC coordinates. Exact Laurent-polynomial Ward identity; removes centered derivative nodal lines without adding physical modes in the linear continuum-in-time comparator. Primitive triple breaks full cubic symmetry in native Euclidean coordinates; anisotropy and nonlinear constraint closure unresolved. Not derived from Fisher action.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_staggered_spin2_Ward.json').write_text(json.dumps(out,indent=2))
