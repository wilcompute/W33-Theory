#!/usr/bin/env python3
"""Finite-coupling exact diagonalization of Z12 twisted gauge condensation.
Flat sector on tetrahedral sphere, 12^3=1728 configurations. All cocycle
phases explicitly included (on sphere pure gauge can be rephased).
Finite size crossover, not a thermodynamic transition/critical exponent.
"""
import numpy as np
from itertools import product,combinations
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
N=12;tri=list(combinations(range(4),3));edges=list(combinations(range(4),2))
omega=lambda a,b,c:(a*((b+c)//12))%2
states=np.array([(0,)+p for p in product(range(12),repeat=3)])
lookup={tuple(p):i for i,p in enumerate(states)};n=len(states)
r=[];c=[];v=[]
for j,p in enumerate(states):
 g={(i,k):int((p[k]-p[i])%12) for i,k in edges}
 for w in range(4):
  for s in range(12):
   t=lambda i:s if i==w else 0
   z={(i,k):(x+t(k)-t(i))%12 for (i,k),x in g.items()};phase=0
   for i,k,l in tri:
    if w in (i,k,l):phase^=omega(g[i,k],g[k,l],t(l))^omega(g[i,k],t(k),z[k,l])^omega(t(i),z[i,k],z[k,l])
   q=p.copy();q[w]+=s;q=(q-q[0])%12
   r.append(lookup[tuple(q)]);c.append(j);v.append(-(-1)**phase/12)
H=coo_matrix((v,(r,c)),shape=(n,n)).tocsr()
assert np.linalg.norm((H-H.T).data)<1e-12
v0=np.random.default_rng(12).normal(size=n)
for d in [3,4,12]:
 bad=np.array([sum((p[k]-p[i])%d!=0 for i,k in edges) for p in states],float)
 K=np.flatnonzero(bad==0);s=H[K][:,K];e0=np.linalg.eigvalsh(s.toarray())
 assert len(K)==(12//d)**3 and np.isclose(e0[0],-4/d)
 if len(e0)>1:assert np.isclose(e0[1]-e0[0],2/d)
 print('d',d,'restricted ground',e0[0],'gap',e0[1]-e0[0] if len(e0)>1 else None)
 violations=[]
 for l in [0,.1,.25,.5,1,2,4,16]:
  vals,vec=eigsh(H+l*diags(bad),k=3,which='SA',v0=v0,tol=1e-10)
  idx=np.argsort(vals);vals=vals[idx];gs=vec[:,idx[0]];viol=(gs**2)@bad
  violations.append(viol)
  assert vals[1]>vals[0] and abs(np.linalg.norm(gs)-1)<1e-10
  if l==0:assert abs(vals[0]+4)<1e-9 and abs(vals[1]-vals[0]-2)<1e-9
  print('lambda,E0,gap,violation',l,vals[0],vals[1]-vals[0],viol)
 assert np.all(np.diff(violations)<0) and violations[-1]<.002
print('PASS finite-coupling flat-sector sphere ED')
