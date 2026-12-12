"""Exact Euclidean/Lorentzian chiral Plebanski cell, closure, simplicity, metric and curvature.
Algebraic comparator; no finite local nonlinear first-class dynamics asserted."""
from itertools import combinations,permutations,product
import sympy as s
import json
P=list(combinations(range(4),2));ix={p:i for i,p in enumerate(P)}
def parity(z):return (-1)**sum(a>b for i,a in enumerate(z) for b in z[i+1:])
Q=s.zeros(6)
for i,(a,b) in enumerate(P):
 for j,(c,d) in enumerate(P):
  if len({a,b,c,d})==4:Q[i,j]=parity((a,b,c,d))
def ext(a,b):return s.Matrix([a[i]*b[j]-a[j]*b[i] for i,j in P])
def forms(e,L):
 v=[]
 for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]:
  v.append((s.I if L else 1)*ext(e.row(0),e.row(i))+ext(e.row(j),e.row(k)))
 return s.Matrix.hstack(*v).T
def twoform(b):
 X=s.zeros(4)
 for i,(a,c) in enumerate(P):X[a,c]=b[i];X[c,a]=-b[i]
 return X
EPS=[(p,parity(p)) for p in permutations(range(4))]
E3=[(p,parity(p)) for p in permutations(range(3))]
def urb(B):
 F=[twoform(B.row(i)) for i in range(3)];U=s.zeros(4)
 for m,n in product(range(4),repeat=2):
  U[m,n]=s.expand(sum(e*f*F[i][m,a]*F[j][b,c]*F[k][d,n] for (a,b,c,d),e in EPS for (i,j,k),f in E3))
 return U
def symfree(X):
 return [X[0,1],X[0,2],X[1,2],X[0,0]-X[1,1],X[1,1]-X[2,2]]
def constraints_der(B,d,L):
 C=symfree(d*Q*B.T+B*Q*d.T)
 if not L:return s.Matrix(C)
 X=d*Q*B.conjugate().T+B*Q*d.conjugate().T
 Y=d*Q*B.T+B*Q*d.T
 return s.Matrix([s.re(x) for x in C]+[s.im(x) for x in C]+[s.re(X[i,i]) for i in range(3)]
  +[f(X[i,j]) for i,j in combinations(range(3),2) for f in (s.re,s.im)]+[s.re(s.trace(Y))])
def run():
 T=list(combinations(range(5),3));Tet=list(combinations(range(5),4))
 C=s.zeros(5,10)
 for k,t in enumerate(Tet):
  for i in range(4):C[k,T.index(t[:i]+t[i+1:])]=(-1)**i
 assert C.rank()==4
 verts=[s.zeros(1,4)]+[s.eye(4).row(i) for i in range(4)]
 ref={}
 for L in (False,True):
  B=forms(s.eye(4),L);U=urb(B);eta=s.diag(-1,1,1,1) if L else s.eye(4);coef=U[1,1]
  assert coef and U==coef*eta
  ref[L]=coef
 frames=[s.eye(4),s.Matrix([[2,1,0,0],[0,1,1,0],[0,0,1,1],[1,0,0,2]]),s.Matrix([[1,0,2,0],[0,2,1,0],[0,1,2,1],[1,0,0,1]])]
 rows=[]
 for e in frames:
  assert e.det()
  for L in (False,True):
   B=forms(e,L);W=(B*Q*B.T).applyfunc(s.expand)
   assert not any(symfree(W)) and W[0,0]==(2*s.I if L else 2)*e.det()
   if L:assert (B*Q*B.conjugate().T).applyfunc(s.expand)==s.zeros(3) and s.re(s.trace(W))==0
   eta=s.diag(-1,1,1,1) if L else s.eye(4)
   U=urb(B);assert U==ref[L]*e.det()*e.T*eta*e
   # all real directions of the local simplicity/reality system
   ds=[]
   for i,j in product(range(3),range(6)):
    d=s.zeros(3,6);d[i,j]=1;ds.append(constraints_der(B,d,L))
    if L:ds.append(constraints_der(B,s.I*d,L))
   J=s.Matrix.hstack(*ds);rank=J.rank()
   assert rank==(20 if L else 5)
   # triangle 2-cochain, doubled integral of constant form
   F=s.Matrix.hstack(*(B*ext(verts[b]-verts[a],verts[c]-verts[a]) for a,b,c in T))
   assert F*C.T==s.zeros(3,5)
   assert F[:,[T.index((0,a+1,b+1)) for a,b in P]]==B
   rows.append(dict(signature='Lorentzian' if L else 'Euclidean',frame_det=int(e.det()),closure_rank=12 if not L else 24,
    reduced_real_dimension=36 if L else 18,simplicity_reality_rank=rank,tetrad_solution_dimension=J.cols-rank,urbantke_factor=str(ref[L])))
 # 3+1 primary simplicity: B0^T E = lapse*I + skew shift, 5 rank.
 E=s.Matrix([[2,1,0],[0,1,1],[1,0,2]]);assert E.det()
 Z=s.Matrix(3,3,s.symbols('b:9'));U=Z.T*E
 J=s.Matrix(symfree(U+U.T)).jacobian(list(Z));assert J.rank()==5
 null=[]
 for M in [s.eye(3)]+[s.eye(3)[:,i]*s.eye(3)[:,j].T-s.eye(3)[:,j]*s.eye(3)[:,i].T for i,j in combinations(range(3),2)]:
  z=(M*E.inv()).T;assert not any(symfree(z.T*E+E.T*z));null.append(s.Matrix(list(z)))
 assert s.Matrix.hstack(*null).rank()==4
 # Curved Regge fan: five congruent simplices around common triangle.
 # Shared tetrahedron isometry fixes hinge, normal-plane rotation rational.
 R=s.eye(4);R[2:4,2:4]=s.Matrix([[s.Rational(7,25),-s.Rational(24,25)],[s.Rational(24,25),s.Rational(7,25)]])
 assert R.T*R==s.eye(4) and R.det()==1
 H=R**5;assert H!=s.eye(4) and H[:2,:2]==s.eye(2)
 # Chiral action on standard self-dual forms induced by frame rotation.
 B=forms(s.eye(4),False);B1=forms(R,False);U=B1*B.T/2
 assert B1==U*B and U.T*U==s.eye(3) and U.det()==1
 # Same shape on either shared tetrahedron: e0,e1, unit radial.
 a=s.Matrix.hstack(s.eye(4)[:,0],s.eye(4)[:,1],s.eye(4)[:,2])
 b=s.Matrix.hstack(s.eye(4)[:,0],s.eye(4)[:,1],R[:,2])
 assert a.T*a==b.T*b==s.eye(3)
 # exact transported group Bianchi telescoping for noncommuting rotations.
 # Six path holonomies with noncommuting rational SO3 rotations.
 U2=s.Matrix([[s.Rational(3,5),-s.Rational(4,5),0],[s.Rational(4,5),s.Rational(3,5),0],[0,0,1]])
 U3=s.Matrix([[1,0,0],[0,s.Rational(5,13),-s.Rational(12,13)],[0,s.Rational(12,13),s.Rational(5,13)]])
 path=[s.prod([ [U,U2,U3][i] for i in p],start=s.eye(3)) for p in [(0,1,2),(1,0,2),(1,2,0),(2,1,0),(2,0,1),(0,2,1)]]
 Hs=[path[i]*path[(i+1)%6].T for i in range(6)]
 assert s.prod(Hs,start=s.eye(3))==s.eye(3) and any(X!=s.eye(3) for X in Hs)
 return dict(simplex_rows=rows,primary_simplicity_rank=5,lapse_shift_dimension=4,curved_fan_cells=5,
  normal_holonomy=[[str(x) for x in r] for r in H[2:4,2:4].tolist()],chiral_holonomy=[[str(x) for x in r] for r in (U**5).tolist()],
  shape_matching=True,nontrivial_curvature=True,Bianchi_exact=True,
  scope='local chiral Plebanski simplicity and Lorentzian reality, exact metric reconstruction and curved shape-matched cells; no nonlinear lattice Hamiltonian constraint closure or emergent gravity proof')
if __name__=='__main__':print(json.dumps(run(),indent=2))
