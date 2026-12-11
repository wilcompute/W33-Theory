"""Relational simplex gravity control: bivector reconstruction, gluing obstruction.
No nonlinear first-class Einstein closure claim."""
import numpy as np,itertools as it
from fractions import Fraction as F
from scipy.linalg import null_space
rng=np.random.default_rng(12881)
pairs=list(it.combinations(range(4),2))
def biv(u,v):return np.array([u[i]*v[j]-u[j]*v[i] for i,j in pairs])
star=np.zeros((6,6),int)
for a,(i,j) in enumerate(pairs):
 for b,(k,l) in enumerate(pairs):
  if len({i,j,k,l})==4:
   t=[i,j,k,l];star[a,b]=(-1)**sum(t[m]>t[n] for m in range(4) for n in range(m+1,4))
assert np.array_equal(star@star,np.eye(6))
for _ in range(12):
 v=np.vstack([np.zeros(4,int),rng.integers(-4,5,(4,4))])
 if abs(np.linalg.det(v[1:]))<.5:continue
 for tet in it.combinations(range(5),4):
  bs=[]
  for j in range(4):
   a,b,c=v[list(tet[:j]+tet[j+1:])]
   bs.append((-1)**j*biv(b-a,c-a))
  assert not np.any(np.sum(bs,axis=0))
  assert not np.any(np.array(bs)@star@np.array(bs).T)
 # Bivector map of invertible tetrad: exterior-square representation.
 A=v[1:].T;B=np.array([biv(A[:,i],A[:,j]) for i,j in pairs]).T
 assert np.allclose(B.T@star@B,np.linalg.det(A)*star)
 # Reconstruct Gram from induced 2-form Gram; for eigenvalues of
 # original SPD metric lambda_i, induced eigenvalues lambda_i lambda_j.
 G=A.T@A;Q=B.T@B
 assert np.allclose(Q,np.array([[G[i,k]*G[j,l]-G[i,l]*G[j,k] for k,l in pairs] for i,j in pairs]))
 # Infinitesimal map Sym4 -> Sym6 is injective at nondegenerate G.
 V=[]
 for i in range(4):
  for j in range(i,4):
   H=np.zeros((4,4));H[i,j]=H[j,i]=1
   V.append([H[i,k]*G[j,l]+G[i,k]*H[j,l]-H[i,l]*G[j,k]-G[i,l]*H[j,k] for i,j in pairs for k,l in pairs])
 assert np.linalg.matrix_rank(V)==10
print('closure, cross simplicity, volume consistency, full metric Jacobian rank10')
# Two disphenoids with all four face areas identical, but different shapes.
# Coordinates (a,b,c),(a,-b,-c),(-a,b,-c),(-a,-b,c).
# Squared face area =4(a²b²+a²c²+b²c²).
def shape(s):
 a,b,c=s
 v=np.array([[a,b,c],[a,-b,-c],[-a,b,-c],[-a,-b,c]])
 areas=[np.linalg.norm(np.cross(v[j]-v[i],v[k]-v[i]))/2 for i,j,k in it.combinations(range(4),3)]
 edges=sorted(np.linalg.norm(v[i]-v[j])**2 for i,j in it.combinations(range(4),2))
 vol=abs(np.linalg.det(v[1:]-v[0]))/6
 return areas,edges,vol
A=shape([1,1,1]);B=shape([np.sqrt(2),np.sqrt(.5),np.sqrt(.8)])
assert np.allclose(A[0],B[0]) and not np.allclose(A[1],B[1])
print('equal shared tetra face areas',A[0],'edge squares',A[1],B[1],'volumes',A[2],B[2])
print('PASS local bivector constraints alone do not enforce area-matched intersimplex shape; need shared edge/metric data')
