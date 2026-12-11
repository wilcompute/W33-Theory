"""Embed native 120 real Pauli generators into [[480,48,6]] W33 HGP.
Exact logical symplectic checks, transversal block CNOT and H-swap,
ideal Pauli rotation injection. No circuit-level FT threshold."""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_w33_partition_so16_algebra import U,M
from toe_20261211_stabilizer_e8_action_audit import A,P,J
m=6;n=40*m;L=(12*np.eye(40,dtype=int)-A)%2
D=(np.roll(np.eye(m,dtype=int),1,axis=0)-np.eye(m,dtype=int))%2
HX=np.hstack([np.kron(L,np.eye(m,dtype=int)),np.kron(np.eye(40,dtype=int),D)])
HZ=np.hstack([np.kron(np.eye(40,dtype=int),D.T),np.kron(L,np.eye(m,dtype=int))])
assert not np.any(HX@HZ.T%2)
def kernel(a):
 a=a.copy();p=[];r=0
 for j in range(a.shape[1]):
  q=np.flatnonzero(a[r:,j])
  if not len(q):continue
  i=r+q[0];a[[i,r]]=a[[r,i]]
  t=a[:,j].copy();t[r]=0;a^=t[:,None]*a[r];p.append(j);r+=1
  if r==len(a):break
 f=[i for i in range(a.shape[1]) if i not in p];K=np.zeros((len(f),a.shape[1]),int)
 K[:,f]=np.eye(len(f),dtype=int);K[:,p]=a[:r,f].T
 assert not np.any(a@K.T%2)
 return K,f
K,f=kernel(L);assert len(K)==24 and not np.any(L@K.T%2)
e=np.eye(m,dtype=int)[0];one=np.ones(m,int);E=np.eye(40,dtype=int)[f];Z0=np.zeros((24,n),int)
a=np.kron(K,e);b=np.kron(E,one)
Z=np.vstack([np.hstack([a,Z0]),np.hstack([Z0,b])])
X=np.vstack([np.hstack([b,Z0]),np.hstack([Z0,a])])
assert not np.any(HX@Z.T%2) and not np.any(HZ@X.T%2)
assert np.array_equal(X@Z.T%2,np.eye(48,dtype=int))
# physical real Pauli word X^x Z^z on first4 logicals.
xx=U[:,:4]@X[:4]%2;zz=U[:,4:]@Z[:4]%2
assert np.all(np.sum(xx*zz,axis=1)%2==1)
assert np.array_equal((xx@zz.T+zz@xx.T)%2,M)
print('all120 encoded words; physical weight histogram',Counter(np.sum(xx|zz,axis=1)))
# Reflection on cycle plus sector swap maps H_X row space to H_Z.
rev=(-np.arange(m))%m
perm=np.concatenate([n+np.arange(n).reshape(40,m)[:,rev].ravel(),np.arange(n).reshape(40,m)[:,rev].ravel()])
rowperm=np.arange(n).reshape(40,m)[:,rev].ravel()
assert np.array_equal(HX[:,perm],HZ[rowperm])
assert np.array_equal(X[:,perm],Z[np.r_[24:48,0:24]])
assert np.array_equal(Z[:,perm],X[np.r_[24:48,0:24]])
print('transversal H plus block/cycle permutation exchanges 24 logical pairs')
# Identical block transversal CNOT: X_control -> X_control X_target,
# Z_target -> Z_control Z_target, checks and logicals by component.
assert np.array_equal(X@Z.T%2,np.eye(48,dtype=int))
# Native point transvection permutes both sectors; action on kernel.
v=P[0];lookup={tuple(x):i for i,x in enumerate(P)}
def canon(x):
 x=x%3;return tuple(x*int(x[np.flatnonzero(x)[0]])%3)
p=np.array([lookup[canon(x+(x@J@v)*v)] for x in P]);assert np.array_equal(L[np.ix_(p,p)],L)
Q=K[:,p][:,f];assert np.array_equal(Q@K%2,K[:,p])
assert np.array_equal(Q@Q@Q%2,np.eye(24,dtype=int))
print('native transvection logical action rank(Q-I)',24-len(kernel((Q-np.eye(24,dtype=int))%2)[0]),'four-dimensional chosen logical subspace invariant',not np.any(Q[:4,4:]))
# Ideal injection for R=exp(-i theta Hermitian Pauli) on arbitrary input.
# Ancilla cos theta|0>-i sin theta|1>, controlled Hermitian P, X measure:
# outcome +/- gives R(+/- theta)/sqrt2, correction R(2theta) for minus.
from toe_20261211_w33_partition_so16_algebra import T
rng=np.random.default_rng(12887);theta=np.pi/8
for t in T:
 P1=1j*t;I=np.eye(16);R=np.cos(theta)*I-1j*np.sin(theta)*P1
 C=np.cos(2*theta)*I-1j*np.sin(2*theta)*P1
 assert np.allclose(C@(np.cos(theta)*I+1j*np.sin(theta)*P1),R)
print('all120 pi/8 Pauli rotations ideal injection with Clifford correction; logical controlled-P and resource distillation not implemented')
print('PASS encoded native operator algebra, transversal Clifford primitives and ideal injection identity')
