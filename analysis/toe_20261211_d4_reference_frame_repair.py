#!/usr/bin/env python3
"""Exhaustive D4 transducer reference-frame repair, Pauli-label level only.
Uses previous certified D4 symmetry group; no phase lift or FT claim.
"""
import numpy as np,itertools as it
from collections import Counter
from toe_20261211_exceptional_geometry_qec import S,B,pairs
M=np.array(sorted({tuple(np.rint(np.linalg.solve(B,a@B/2)).astype(int).flatten()%2) for a in S})).reshape(-1,4,4)
n=len(M);assert n==48
lookup={tuple(m.flat):i for i,m in enumerate(M)}
e=lookup[tuple(np.eye(4,dtype=int).flat)]
mult=np.array([[lookup[tuple((a@b%2).flat)] for b in M] for a in M])
W=np.array([[[(m[i,k]*m[j,l]-m[i,l]*m[j,k])%2 for k,l in pairs] for i,j in pairs] for m in M])
R=np.array([v for v in it.product(range(2),repeat=4) if any(v) and not np.any(B.T@B@np.array(v)%2)])
Ra=np.array([[np.flatnonzero(np.all(R==m@v%2,axis=1))[0] for v in R] for m in M])
V=np.array(list(it.product(range(2),repeat=6)))
F=np.array([[u,v,u^v] for u,v in it.product(V,repeat=2)])
P=np.array([[int(len(set(a+b))==4) for b in pairs] for a in pairs])
good=np.array([np.all(F@m.T%2==F[:,r,:],axis=(1,2)) for m,r in zip(W,Ra)])
subs={frozenset([e])};todo=list(subs)
while todo:
 h=todo.pop()
 for a in range(n):
  if a in h:continue
  s=set(h)|{a};old=-1
  while old!=len(s):
   old=len(s);l=list(s);s.update(mult[np.ix_(l,l)].ravel())
  s=frozenset(s)
  if s not in subs:subs.add(s);todo.append(s)
assert len(subs)==52
c=Counter();winners=[]
for h in subs:
 f=F[np.all(good[list(h)],axis=0)];a=f[:,0];b=f[:,1]
 for i in range(len(f)):
  pairing=(a[i]@P@b.T+b[i]@P@a.T)%2
  if np.any(pairing):
   j=np.flatnonzero(pairing)[0];c[len(h)]+=1;winners.append((len(h),h,f[i],f[j]));break
assert c=={1:1,2:7,3:4,4:4,6:4}
print('subgroups',Counter(map(len,subs)),'symplectic embedding subgroups',c)
_,h,f,g=sorted(winners,key=lambda x:(-x[0],tuple(sorted(x[1]))))[0]
assert len({tuple(Ra[i]) for i in h})==3
# Orbit of pair of maps under all G, including inverse action on R.
frames={}
for i in range(n):
 inv=np.argsort(Ra[i])
 a=f[inv]@W[i].T%2;b=g[inv]@W[i].T%2
 frames.setdefault(tuple(np.concatenate((a,b),axis=1).flat),[]).append(i)
assert len(frames)==8 and all(len(s)==6 for s in frames.values())
assert set(next(s for s in frames.values() if e in s))==set(h)
for key in frames:
 a=np.array(key).reshape(3,12)
 assert (a[0,:6]@P@a[1,6:]+a[1,:6]@P@a[0,6:])%2==1
 for i in range(n):
  inv=np.argsort(Ra[i]);b=a[inv];t=np.concatenate((b[:,:6]@W[i].T%2,b[:,6:]@W[i].T%2),axis=1)
  assert tuple(t.flat) in frames
print('8-element transitive frame orbit, maximal stabilizer 6; example maps',f,g)
print('PASS label-level covariance; no coherent Clifford phase lift claimed')
