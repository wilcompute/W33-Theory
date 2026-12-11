"""Order-four geometric normalizer of Tian-Yau projective syzygy H27.
Certify exact lift of the class stabilizer and invariant cubic dimension.
Surface symmetry, not symmetry of fixed CY bilinear or quotient vacuum."""
import itertools as it,numpy as np,sympy as sp
from sympy.polys.matrices import DomainMatrix
from toe_20261211_tianyau_native_h27_projective_syzygy import Z,X,st,pts,linevec,J,xx,f,omega,Kf,red,clean
# Choose exact order4 projective monomial automorphism in stabilizer.
pi=(3,2,0,1);ex=(0,0,0,1);assert (pi,ex) in st
def action(x):return [red(x[k]*omega**e) for k,e in zip(pi,ex)]
rows=[]
for x in pts:
 a=linevec(x);b=linevec(action(x))
 for i,j in it.combinations(range(3),2):
  row=[0]*9
  for k in range(3):row[3*i+k]=red(b[j]*a[k]);row[3*j+k]=red(-b[i]*a[k])
  rows.append(row)
 if len(rows)%30==0:
  N=DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(Kf).nullspace().to_Matrix()
  if N.rows==1:break
assert N.rows==1
C=sp.Matrix(3,3,list(N));assert red(C.det())!=0
C=clean(C/next(t for t in C if t))
JJ=J.subs(dict(zip(xx,[xx[k]*omega**e for k,e in zip(pi,ex)])),simultaneous=True)
F=sp.Poly(f,*xx,extension=omega)
for i,j in it.product(range(3),repeat=2):
 for q in (C*J[:,i]).cross(JJ[:,j]):
  assert sp.Poly(q,*xx,extension=omega).rem(F).is_zero
P=clean(C**4);assert P==P[0,0]*sp.eye(3) and P[0,0]!=0
C=clean(C*red(C.det())/P[0,0])
assert clean(C**4)==sp.eye(3) and red(C.det())==1
# Previous exact matrices had cube -I. Normalize exactly in Q(omega).
Z=-Z;X=-X
assert clean(Z**3)==clean(X**3)==sp.eye(3)
v=DomainMatrix.from_Matrix(Z-sp.eye(3)).convert_to(Kf).nullspace().to_Matrix().T
assert v.shape==(3,1)
B=clean(sp.Matrix.hstack(v,X*v,X**2*v))
assert red(B.det())!=0
assert clean(B.inv()*Z*B)==sp.diag(1,omega,red(omega**2))
assert clean(B.inv()*X*B)==sp.Matrix([[0,0,1],[1,0,0],[0,1,0]])
F4=clean(B.inv()*C*B)
# Exact normalizer action and order4 symplectic quotient on H/Z.
W={q:clean(omega**q[2]*Z**q[0]*X**q[1]) for q in it.product(range(3),repeat=3)}
def identify(M):
 q=[k for k,v in W.items() if clean(M-v)==sp.zeros(3)]
 assert len(q)==1;return q[0]
a=identify(clean(C*Z*C.inv()));b=identify(clean(C*X*C.inv()))
S=np.array([a[:2],b[:2]]).T
assert np.array_equal(S@S%3,2*np.eye(2,dtype=int))
print('exact order4 geometric normalizer acts on (Z,X) by',a,b,'symplectic quotient',S.tolist())
# H27 has three invariant tensors supported on simultaneous cyclic
# triples sum0. Compute exact matrix of F4 on these tensors.
reps=[(0,0,0),(0,1,2),(0,2,1)]
O=[[tuple((j+k)%3 for j in a) for k in range(3)] for a in reps]
M=sp.Matrix(3,3,lambda i,j:red(sum(sp.prod(F4[r,s] for r,s in zip(reps[i],b)) for b in O[j])))
for a in it.product(range(3),repeat=3):
 for j in range(3):
  v=red(sum(sp.prod(F4[r,s] for r,s in zip(a,b)) for b in O[j]))
  z=next((i for i,orb in enumerate(O) if a in orb),None)
  assert v==(0 if z is None else M[z,j])
assert clean(M*sp.Matrix([0,1,-1]))==sp.Matrix([0,1,-1])
t=sp.symbols('t');P=sp.Poly(M.charpoly(t).as_expr()-(t-1)*(t*t+1),t)
assert all(red(x)==0 for x in P.coeffs())
print('cubic invariant action matrix',M.tolist(),'characteristic polynomial (t-1)(t²+1)')
print('PASS exact H27 semidirect C4 order108 lift, unique invariant tensor on U^3 is alternating determinant; no CY C4 symmetry asserted')
