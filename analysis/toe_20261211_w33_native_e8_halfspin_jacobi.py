"""Standard compact E8 = so16 + real half-spin128, explicitly in
the native W33 partition basis. Exact Clifford and three-spinor
Jacobi certificate. This is an algebraic completion, not physical dynamics."""
import numpy as np,itertools as it
from toe_20261211_w33_partition_so16_algebra import T,U,M
# Octonionic left multiplication gives Cl(0,7), then double to Cl(8,0).
mul={}
for a in range(1,8):
 mul[0,a]=(a,1);mul[a,0]=(a,1);mul[a,a]=(0,-1)
mul[0,0]=(0,1)
for a,b,c in [(1,2,3),(1,4,5),(1,7,6),(2,4,6),(2,5,7),(3,4,7),(3,6,5)]:
 for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:
  mul[i,j]=(k,1);mul[j,i]=(k,-1)
L=[]
for a in range(1,8):
 m=np.zeros((8,8),dtype=np.int8)
 for j in range(8):i,s=mul[a,j];m[i,j]=s
 L.append(m)
I=np.eye(8,dtype=np.int8);O=np.zeros_like(I)
for i,j in it.product(range(7),repeat=2):assert np.array_equal(L[i]@L[j]+L[j]@L[i],-2*I*(i==j))
G=[np.block([[O,a],[-a,O]]) for a in L]+[np.block([[O,I],[I,O]])]
K=np.eye(16,dtype=np.int8)
for a in G:K=K@a
assert np.array_equal(K@K,np.eye(16,dtype=np.int8))
GG=[np.kron(a,np.eye(16,dtype=np.int8)) for a in G]+[np.kron(K,a) for a in G]
# signed permutation row representation, exact multiplication.
def perm(a):
 ix=np.argmax(abs(a),axis=1);sg=a[np.arange(len(a)),ix];assert np.all(abs(sg)==1)
 return ix,sg
def prod(a,b):
 p,s=a;q,t=b;return q[p],s*t[p]
def dense(a):
 p,s=a;z=np.zeros((len(p),len(p)),dtype=np.int8);z[np.arange(len(p)),p]=s;return z
G=list(map(perm,GG));eye=(np.arange(256),np.ones(256,dtype=np.int8))
for i,j in it.product(range(16),repeat=2):
 p,s=prod(G[i],G[j]);q,t=prod(G[j],G[i]);assert np.array_equal(p,q) and np.array_equal(s,t if i==j else -t)
 if i==j:assert np.array_equal(p,eye[0]) and np.array_equal(s,eye[1])
chi=eye
for g in G:chi=prod(chi,g)
assert np.array_equal(chi[0],eye[0])
keep=np.flatnonzero(chi[1]==1);assert len(keep)==128
ij=list(it.combinations(range(16),2));B=np.array([dense(prod(G[i],G[j]))[np.ix_(keep,keep)] for i,j in ij])
assert np.array_equal(B.transpose(0,2,1),-B)
assert np.array_equal(B.reshape(120,-1).astype(np.int16)@B.reshape(120,-1).T,128*np.eye(120,dtype=int))
# Spin representation rho(Eij)=B_ij/2, follows exactly from CAR.
# Verify pure-spinor Jacobi Fierz tensor, block by first index.
# F_ijkl=sum_a B_aij B_akl. Identity F_ijkl+F_jkil+F_kijl=0.
for i in range(128):
 t=np.zeros((128,128,128),dtype=np.int16)
 for a in range(120):
  j=np.flatnonzero(B[a,i])[0];t[j]+=B[a,i,j]*B[a]
 assert not np.any(t+t.transpose(1,2,0)-t.transpose(1,0,2)),i
print('all 128^4 Fierz/Jacobi tensor entries vanish exactly',128**4,flush=True)
# Native so16 T basis is orthogonal with metric -tr(T_i T_j)/2=8 delta.
C=np.array([[t[i,j] for i,j in ij] for t in T],dtype=np.int16)
assert np.array_equal(C@C.T,8*np.eye(120,dtype=int))
R=np.array([sum((int(x)*B[j].astype(np.int16) for j,x in enumerate(c) if x),np.zeros((128,128),np.int16)) for c in C])
# R=2rho(T); [R_i,R_j]=2 R_[T_i,T_j], native [T_i,T_j]=±2T_k.
rng=np.random.default_rng(12885);ix={tuple(u):i for i,u in enumerate(U)}
for i,j in rng.integers(0,120,(32,2)):
 r=R[i]@R[j]-R[j]@R[i]
 if M[i,j]:
  k=ix[tuple((U[i]+U[j])%2)];sg=(-1)**int(U[i,4:]@U[j,:4]);assert np.array_equal(r,4*sg*R[k])
 else:assert not np.any(r)
# Spinor bracket in native basis: [s,t]=sum <R_i s,t> T_i/16.
# Positive invariant inner product (so16 metric8 I, spinor Euclidean).
# Rank120 of spinor->so16 bilinear map verified by orthogonality.
assert np.array_equal(R.reshape(120,-1)@R.reshape(120,-1).T,1024*np.eye(120,dtype=int))
print('native basis spinor bracket surjects onto all 120 generators; 32 mixed brackets checked')
print('PASS standard compact E8 algebra in W33 partition-labeled so16 basis; half-spin supplied by Clifford construction, not forced by graph')
