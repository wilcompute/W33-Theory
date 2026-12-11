#!/usr/bin/env python3
"""D4 GKP to toric homology equivariance obstruction.
Exact binary enumeration; no claim against other symmetry actions,
ancilla-assisted protocols, or non-equivariant logical swaps.
"""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_exceptional_geometry_qec import S,B,pairs
M=[np.rint(np.linalg.solve(B,a@B/2)).astype(int)%2 for a in S]
def wedge(m):
 return np.array([[(m[i,k]*m[j,l]-m[i,l]*m[j,k])%2 for k,l in pairs] for i,j in pairs])
W=np.array([wedge(m) for m in M])
V4=np.array(list(it.product(range(2),repeat=4)))
rad=np.array([v for v in V4 if not np.any(B.T@B@v%2) and any(v)])
assert len(rad)==3 and np.array_equal(rad[0]^rad[1],rad[2])
R=np.array([[np.flatnonzero(np.all(rad==m@v%2,axis=1))[0] for v in rad] for m in M])
V=np.array(list(it.product(range(2),repeat=6)))
P=np.array([[int(len(set(a+b))==4) for b in pairs] for a in pairs])
assert np.all((W.transpose(0,2,1)@P@W)%2==P)
def hom(ids):
 fs=[]
 for u,v in it.product(V,repeat=2):
  f=np.array([u,v,u^v])
  if np.array_equal(np.einsum('gij,rj->gri',W[list(ids)],f)%2,f[R[list(ids)]]):fs.append(f)
 return fs
assert len(hom(range(len(W))))==1
print('Hom(R,H2) is zero under passive 96; hence also Hom(R,H2+H2*)=0')
R4=np.vstack([np.zeros(4,int),rad]);cls=[]
for v in V4:
 if not any(any(np.array_equal(v^r,w) for r in R4) for w in cls):cls.append(v)
def cos(v):return next(i for i,w in enumerate(cls) if any(np.array_equal(v^r,w) for r in R4))
T=np.array([[cos(m@v%2) for v in cls] for m in M])
assert len({(tuple(r),tuple(t)) for r,t in zip(R,T)})==6
# Condense the commuting electric and magnetic wedge^2 R labels.
a,b=rad[:2];l=np.array([(a[i]*b[j]-a[j]*b[i])%2 for i,j in pairs])
C=np.array([v for v in V if v@P@l%2==0]);Q=[]
for v in C:
 if not any(np.array_equal(v,w) or np.array_equal(v^l,w) for w in Q):Q.append(v)
Q=np.array(Q);assert len(Q)==16
def qcos(v):return next(i for i,w in enumerate(Q) if np.array_equal(v,w) or np.array_equal(v^l,w))
Qact=np.array([[qcos(w@v%2) for v in Q] for w in W])
add=np.array([[qcos(v^w) for w in Q] for v in Q])
for name,ids,expect in [('full',range(len(W)),(2,0)),('T-fix',np.where(T[:,1]==1)[0],(16,0)),('T-kernel',np.where(np.all(T==np.arange(4),axis=1))[0],(256,32640))]:
 ids=np.array(list(ids));Fq=[]
 for u,v in it.product(range(16),repeat=2):
  f=np.array([u,v,add[u,v]])
  if np.array_equal(Qact[ids[:,None],f[None,:]],f[R[ids]]):Fq.append(f)
 bcnt=Counter(int((Q[f[0]]@P@Q[g[1]]+Q[f[1]]@P@Q[g[0]])%2) for f,g in it.product(Fq,repeat=2))
 assert (len(Fq),bcnt[1])==expect
 print(name,'reduced Hom size',len(Fq),'Pauli pairing census',bcnt)
# No section S3 -> homological image of order 48 with triality projection.
Ms={tuple(m.flat):i for i,m in enumerate(M)};I4=np.eye(4,dtype=int)
assert len(Ms)==48
sections=[]
for i in Ms.values():
 a=M[i]
 if np.array_equal(a,I4) or not np.array_equal(a@a%2,I4) or sum(R[i]==np.arange(3))!=1:continue
 for j in Ms.values():
  b=M[j]
  if not np.array_equal(b@b@b%2,I4) or sum(R[j]==np.arange(3))!=0:continue
  if np.array_equal(a@b@a%2,b@b%2):sections.append((i,j))
assert not sections
print('No splitting S3 subgroup of homological image; PASS')
