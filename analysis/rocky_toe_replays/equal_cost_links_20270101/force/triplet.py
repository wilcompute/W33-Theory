"""Native neutral and tetrahedral-gauge-active triplet syndrome modes."""
from itertools import permutations,combinations
from fractions import Fraction as F
import math,json,numpy as np
from scipy.linalg import null_space

def chars(cyc):
 a=[1]+[0]*5
 for k in cyc:
  for j in range(5,k-1,-1):a[j]+=a[j-k]
 return a[5]-a[4]
s=F(chars([2]+[1]*9),132)
a3=F(chars([3]+[1]*8),132);a22=F(chars([2,2]+[1]*7),132)
assert s==F(4,11)
# star covariance from edge contractions: for a fixed star i, there are 10 diagonal
# pairs, 90 distinct pairs sharing center. Centered diagonal star norm.
star_diag=10+90*a3-(10*s)**2
kappa=star_diag*F(11,10)
assert kappa==F(21,22)
B=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],dtype=np.int64)/2
assert np.allclose(B.T@B,np.eye(3))
PER=list(permutations(range(4)));idx={p:i for i,p in enumerate(PER)}
def mul(p,q):return tuple(p[q[i]] for i in range(len(p)))
def inv(p):return tuple(p.index(i) for i in range(len(p)))
ONE=tuple(range(4))
REP={}
for p in PER:
 M=np.zeros((4,4))
 for i,j in enumerate(p):M[j,i]=1
 O=np.rint(B.T@M@B).astype(np.int64)
 assert np.allclose(O.T@O,np.eye(3))
 REP[p]=O
assert all(np.array_equal(REP[mul(p,q)],REP[p]@REP[q]) for p in PER for q in PER)
TAU=[p for p in PER if sum(a!=b for a,b in enumerate(p))==2]
def ranklie(p):
 G=[(REP[q]-np.eye(3,dtype=np.int64)*int(np.trace(REP[q]))*pow(3,-1,p))%p for q in TAU]
 rows=[];piv=[]
 def add(X):
  v=X.ravel().copy()%p
  for r,k in zip(rows,piv):v=(v-v[k]*r)%p
  nz=np.flatnonzero(v)
  if len(nz):
   k=int(nz[0]);rows.append(v*pow(int(v[k]),-1,p)%p);piv.append(k)
 for A in G:add(A)
 k=0
 while k<len(rows):
  A=rows[k].reshape(3,3)
  for C in G:add(A@C-C@A)
  k+=1
 return len(rows)
assert ranklie(257)==8 and ranklie(509)==8
def native():
 # Actual 132D weight-five spin raising kernel of eleven ray spins.
 W=list(combinations(range(11),5));Q=list(combinations(range(11),4));iw={q:i for i,q in enumerate(W)};iq={q:i for i,q in enumerate(Q)}
 D=np.zeros((len(Q),len(W)))
 for j,q in enumerate(W):
  for r in q:D[iq[tuple(x for x in q if x!=r)],j]=1
 U=null_space(D);assert U.shape==(462,132)
 stars=np.zeros((11,132,132))
 trans={}
 for i,j in combinations(range(11),2):
  p=list(range(11));p[i],p[j]=p[j],p[i]
  perm=[iw[tuple(sorted(p[x] for x in a))] for a in W]
  G=U.T@U[perm];trans[i,j]=G;stars[i]+=G;stars[j]+=G
 stars-=np.eye(132)[None]*float(10*s)
 C=B.T@stars[:4].reshape(4,-1)/math.sqrt(float(kappa));trip=C.reshape(3,132,132)
 # neutral singlet: selected tetrahedron vs the seven other ray labels.
 f=np.array([7.]*4+[-4.]*7);f/=np.linalg.norm(f)
 neutral=np.einsum('i,ijk->jk',f,stars)/math.sqrt(float(kappa))
 modes=np.concatenate((neutral[None],trip))
 gram=np.einsum('aij,bji->ab',modes,modes)/132
 assert np.max(abs(gram-np.eye(4)))<1e-10
 err=0.
 for q in TAU:
  i,j=[i for i in range(4) if q[i]!=i];G=trans[i,j]
  M=np.array([G@E@G.T for E in trip])
  pred=np.einsum('ji,jab->iab',REP[q],trip)
  err=max(err,np.max(abs(M-pred)),np.linalg.norm(G@neutral@G.T-neutral))
 assert err<1e-10
 return dict(ray_weight_space=len(W),actual_replica_dim=132,exact_star_mean=str(10*s),exact_star_standard_covariance_coefficient=str(kappa),Hilbert_Schmidt_mode_Gram_residual=float(np.max(abs(gram-np.eye(4)))),actual_conjugation_triplet_neutral_residual=float(err),group_elements=24,exact_multiplication_checks=24**2,Lie_ranks_mod257_509=[ranklie(257),ranklie(509)],neutral_and_triplet_native_repaired_gap=2,triplet_real_representation=True)
if __name__=='__main__':
 out=native();print(json.dumps(out,indent=2));open('triplet.json','w').write(json.dumps(out,indent=2)+'\n')
