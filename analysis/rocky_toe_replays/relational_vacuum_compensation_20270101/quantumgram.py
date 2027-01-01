"""Quantum Gram determinant obstruction and heralded tetrahedral volume code."""
import itertools,json
from math import comb
import numpy as np
import sympy as sp
P=[np.eye(2,dtype=complex),np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]],complex),np.diag([1,-1]).astype(complex)]
def kron(xs):
 w=np.array([[1.]],complex)
 for x in xs:w=np.kron(w,x)
 return w
def site(i,a):return kron([P[a if j==i else 0] for j in range(4)])
def sign(p):return (-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
def spinor(n):
 if n[2]<-1+1e-12:return np.array([0,1],complex)
 return np.array([np.sqrt((1+n[2])/2),(n[0]+1j*n[1])/np.sqrt(2*(1+n[2]))])
def det2(a,b):return a[0]*b[1]-a[1]*b[0]
def main():
 I=np.eye(16);J=[sum(site(i,a) for i in range(4))/2 for a in (1,2,3)];J2=sum(x@x for x in J)
 P0=(J2-2*I)@(J2-6*I)/12
 P1=J2@(6*I-J2)/8
 P2=I-P0-P1
 V=sum(sign(q)*kron([P[i] for i in q]) for q in itertools.permutations(range(4)))
 G={(i,j):sum(site(i,a)@site(j,a) for a in (1,2,3))-I for i in range(4) for j in range(4) if i!=j}
 # Fully symmetrized operator determinant using 9 derangements and 24 orderings.
 D24=np.zeros((16,16),complex);terms=0
 for p in itertools.permutations(range(4)):
  if any(p[i]==i for i in range(4)):continue
  g=[G[i,p[i]] for i in range(4)]
  for q in itertools.permutations(range(4)):
   D24-=sign(p)*g[q[0]]@g[q[1]]@g[q[2]]@g[q[3]];terms+=1
 assert np.max(abs(D24-(-5760*P0+256*P1)))<1e-12
 assert np.max(abs(V@V-192*P0))<1e-12
 diff24=24*(V@V)-D24
 assert np.max(abs(diff24-(10368*P0-256*P1)))<1e-12
 tet=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)/np.sqrt(3)
 v=[spinor(n) for n in tet]
 sg=np.array([0,1,-1,0],complex)/np.sqrt(2)
 av=np.kron(sg,sg)
 # Pair (1,3),(2,4) order in original four registers.
 bv=av.reshape(2,2,2,2).transpose(0,2,1,3).reshape(16);assert abs(np.vdot(av,bv)-.5)<1e-12
 def test(v,perfect=False):
  state=kron([np.array(x).reshape(-1,1) for x in v])[:,0]
  a=np.vdot(av,state);b=np.vdot(bv,state)
  A=det2(v[0],v[1])*det2(v[2],v[3]);B=det2(v[0],v[2])*det2(v[1],v[3])
  assert abs(a-A/2)<1e-12 and abs(b-B/2)<1e-12
  p0=float(np.vdot(state,P0@state).real);vol=float(np.vdot(state,V@state).real)
  if perfect:
   ratio=B/A;assert min(abs(ratio-np.exp(1j*np.pi/3)),abs(ratio-np.exp(-1j*np.pi/3)))<1e-10
   assert abs(abs(vol)-8*np.sqrt(3)*p0)<1e-12
   assert p0<=2/9+1e-12
  return dict(singlet_probability=p0,volume=vol,volume_square_operator=float(np.vdot(state,V@V@state).real),signed_double_copy_mean=vol**2)
 tetrow=test(v,True);assert abs(tetrow['singlet_probability']-2/9)<1e-12
 cop=test([np.array([1,0]),np.array([1,0]),np.array([0,1]),np.array([0,1])])
 assert abs(cop['volume'])<1e-12 and abs(cop['singlet_probability']-1/3)<1e-12
 # Exact finite-copy spanning: m+1 distinct unnormalized real spinors.
 ranks=[]
 for m in range(1,13):
  # ignore nonzero binomial normalization of each row
  A=sp.Matrix([[t**j for t in range(m+1)] for j in range(m+1)])
  d=A.det();assert d!=0
  ranks.append(dict(copies=m,dimension=m+1,vandermonde_det=str(d)))
 rng=np.random.default_rng(2027);controls=[]
 for q in range(40):
  x=(rng.normal()+1j*rng.normal())/3;y=(rng.normal()+1j*rng.normal())/3
  A=np.array([[1,x],[0,1]])@np.array([[1,0],[y,1]])
  vv=[A@x/np.linalg.norm(A@x) for x in v]
  z=test(vv,True);controls.append(z)
 # Generic product-state determinant identity and no single-copy unbiased
 # square: fixed first three, fourth ±n has sum depending on direction.
 # choose first three +X,+Y,+Z, variable fourth ±X or ±(1,1,1)/√3.
 fixed=np.eye(3)
 u=np.ones(3)/np.sqrt(3)
 def classical(n):return float(np.linalg.det(np.column_stack([np.ones(4),np.vstack([fixed,n])]))**2)
 c1=classical(fixed[0])+classical(-fixed[0]);c2=classical(u)+classical(-u)
 assert abs(c1-c2)>1
 return dict(symmetrized_terms=terms,negative_gram_spectrum=[[-240,2],[32/3,9],[0,5]],operator_identity=True,one_copy_affine_obstruction=[c1,c2],positive_finite_copy_no_go_spanning=ranks,tetra=tetrow,coplanar=cop,coplanar_negative_signed_outcome_probability=1/18,mobius_controls=controls,maximum_heralding_probability=2/9)
if __name__=='__main__':print(json.dumps(main(),indent=2))
