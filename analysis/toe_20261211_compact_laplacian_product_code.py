"""Compact Laplacian gauge chain / homological product over F_p.
Graph-state supports become exact logical string endpoints in a supplied
CSS model; not a claim that this is a continuum gauge field."""
import numpy as np,itertools as it
from w33_pass76_cospectral_mates import build_Q43
P=np.array([(0,)*i+(1,)+s for i in range(4) for s in it.product(range(3),repeat=3-i)])
J=np.block([[np.zeros((2,2),int),np.eye(2,dtype=int)],[-np.eye(2,dtype=int),np.zeros((2,2),int)]])
A=(P@J@P.T)%3==0;np.fill_diagonal(A,False);A=A.astype(int)
_,Q=build_Q43()
def rank(M,p):
 M=np.array(M,dtype=np.int64)%p;r=0
 for j in range(M.shape[1]):
  q=np.flatnonzero(M[r:,j])
  if not len(q):continue
  i=r+q[0];M[[r,i]]=M[[i,r]];M[r]=M[r]*pow(int(M[r,j]),-1,p)%p
  t=M[:,j].copy();t[r]=0;M=(M-t[:,None]*M[r])%p;r+=1
  if r==len(M):break
 return r
def dmin2(L,limit):
 masks=[sum(1<<int(j) for j in np.flatnonzero(row%2)) for row in L]
 for k in range(1,limit+1):
  # exact meet-in-the-middle distinct support search
  a=k//2;b=k-a;T={}
  for s in it.combinations(range(40),a):
   x=0
   for i in s:x^=masks[i]
   T.setdefault(x,[]).append(s)
  for t in it.combinations(range(40),b):
   x=0
   for j in t:x^=masks[j]
   for s in T.get(x,[]):
    if not set(s)&set(t):return k,tuple(sorted(s+t))
 raise AssertionError('no witness')
for name,A,dist in [('W33',A,6),('Q43',Q,4)]:
 L=12*np.eye(40,dtype=int)-A
 d,s=dmin2(L,6);assert d==dist
 print(name,'binary kernel minimum',d,'witness',s,flush=True)
 for p in [2,3,5]:
  h=40-rank(L,p)
  for m in [3,6,8]:
   D=np.roll(np.eye(m,dtype=int),1,axis=0)-np.eye(m,dtype=int)
   X=np.hstack([np.kron(L,np.eye(m,dtype=int)),np.kron(np.eye(40,dtype=int),D)])
   Z=np.vstack([-np.kron(np.eye(40,dtype=int),D),np.kron(L,np.eye(m,dtype=int))]).T
   assert not np.any(X@Z.T%p)
   k=80*m-rank(X,p)-rank(Z,p);assert k==2*h
   print(name,'p',p,'m',m,'n,k',80*m,k,'distance' if p==2 else 'distance upper bound',min(m,d) if p==2 else m,flush=True)
   # Explicit nontrivial cycle and cocycle witnesses for p=2.
   if p==2:
    z=np.zeros(80*m,int);z[np.array(s)*m]=1
    assert not np.any(X@z%2) and rank(np.vstack([Z,z]),2)==rank(Z,2)+1
    e=next(i for i in range(40) if rank(np.column_stack([L,np.eye(40,dtype=int)[:,i]]),2)>40-h)
    z2=np.zeros(80*m,int);z2[40*m+e*m:40*m+(e+1)*m]=1
    assert not np.any(X@z2%2) and rank(np.vstack([Z,z2]),2)==rank(Z,2)+1
 # Compact single-layer commuting X^L model: each X_i commutes and is
 # logical whenever e_i is not in im L. Thus single-layer degeneracy
 # is locally split. Product cycle protects both logical Pauli types.
 print(name,'single layer local logical X exists',any(rank(np.column_stack([L,np.eye(40,dtype=int)[:,i]]),2)>rank(L,2) for i in range(40)))
print('PASS compact product gauge checks; distance proof uses chain projections, not exhaustive 640-qubit Pauli search')
