"""Exact ADE root cocycle orientation gauge, nested kernel transports, and twist falsifiers."""
import numpy as np
import sympy as sp
from itertools import product,combinations
from collections import deque,Counter
import json
from toe_20261212_exceptional_observability import modular_rank

def system(n):
 edges=[(i,i+1) for i in range(n-2)]+[(2,n-1)]
 G=2*np.eye(n,dtype=np.int64)
 for i,j in edges:G[i,j]=G[j,i]=-1
 L=np.tril(G,-1)+np.eye(n,dtype=np.int64)
 S=[np.eye(n,dtype=np.int64)-np.outer(np.eye(n,dtype=np.int64)[:,i],G[i]) for i in range(n)]
 roots=set(tuple(v) for v in np.eye(n,dtype=int));q=deque(roots)
 while q:
  v=np.array(q.popleft())
  for s in S:
   t=tuple(s@v)
   if t not in roots:roots.add(t);q.append(t)
 R=np.array(sorted(roots));A=(R@G@R.T==1).astype(np.int64)
 B=A*(1-2*(R@L@R.T%2));W=-np.array(sp.Matrix(L).inv(),int)@L.T
 ix={tuple(v):i for i,v in enumerate(R)};f=np.array([ix[tuple(W@v)] for v in R])
 orbit=[];rem=set(range(len(R)))
 while rem:
  a=min(rem);o=[a];b=f[a]
  while b!=a:o.append(b);b=f[b]
  rem-=set(o);orbit.append(o)
 # Orientations are all reachable by source/sink Weyl reflections.
 seen={tuple(L.ravel())};q=deque([L]);checks=0
 while q:
  M=q.popleft()
  for i,s in enumerate(S):
   r=M[i].copy();c=M[:,i].copy();r[i]=c[i]=0
   if np.any(r) and np.any(c):continue
   K=s.T@M@s
   want=M.copy();want[i,:]=M[:,i];want[:,i]=M[i,:]
   assert np.array_equal(K,want)
   checks+=1;t=tuple(K.ravel())
   if t not in seen:seen.add(t);q.append(K)
 assert len(seen)==2**(n-1)
 # Exact rational basis from periodic orbit patterns (period 3,2,1).
 per={6:3,7:2,8:1}[n]
 U=np.zeros((len(R),n*per),int)
 for i,o in enumerate(orbit):
  for k,j in enumerate(o):U[j,i*per+k%per]=1
 T=sp.Matrix(B@U);N=sp.polys.matrices.DomainMatrix.from_Matrix(T).nullspace().to_Matrix().T
 K=sp.Matrix(U)*N
 assert K.cols==8 and sp.Matrix(B)*K==sp.zeros(len(R),8)
 assert modular_rank(B)==len(R)-8
 # arbitrary symmetric alternating mod2 twists preserve cocycle commutator
 # and diagonal quadratic refinement, but need not be permutation-gauge.
 rng=np.random.default_rng(n);hist=Counter();witness={}
 for _ in range(64):
  M=np.triu(rng.integers(0,2,size=(n,n)),1);M=M+M.T
  Z=B*(1-2*(R@M@R.T%2))
  rk=modular_rank(Z)
  hist[len(R)-rk]+=1;witness.setdefault(len(R)-rk,(M,Z))
 pos=[i for i,r in enumerate(R) if next(x for x in r if x)>0];neg=[ix[tuple(-R[i])] for i in pos]
 cert=[]
 for key in sorted({min(hist),max(hist)}):
  M,Z=witness[key]
  C=Z[np.ix_(pos,pos)]+Z[np.ix_(pos,neg)]
  O=Z[np.ix_(pos,pos)]-Z[np.ix_(pos,neg)]
  ranks=[sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix(A0)).rank() for A0 in (C,O)]
  null=len(R)-sum(ranks);assert null<=key
  cert.append(dict(twist=M.tolist(),modular_nullity=key,exact_nullity=null,even_nullity=len(pos)-ranks[0],odd_nullity=len(pos)-ranks[1]))
 return R,B,K,dict(rank=n,orientations=len(seen),source_sink_checks=checks,twisted_modular_nullities=dict(hist),exact_twist_witnesses=cert,orbit_length=len(orbit[0]),basis_period=per)

def run():
 systems=[system(n) for n in (6,7,8)]
 rows=[]
 for i,j in combinations(range(3),2):
  R,B,K,_=systems[i];S,C,L,_=systems[j]
  n,m=R.shape[1],S.shape[1]
  # nested E6/E7/E8 root systems: final branching vertex maps to final.
  ix={tuple(v):k for k,v in enumerate(S)}
  ids=[ix[tuple(list(v[:-1])+[0]*(m-n)+[v[-1]])] for v in R]
  assert np.array_equal(C[np.ix_(ids,ids)],B)
  G=L[ids,:].T*K
  rank=G.rank()
  # Orthogonal-projector compression map singular values independent of basis.
  def orth(M):return np.linalg.qr(np.array(M,float))[0]
  sv=np.linalg.svd(orth(L)[ids,:].T@orth(K),compute_uv=False)
  rows.append(dict(source=n,target=m,exact_overlap_rank=rank,singular_values=sv.tolist(),
    overlap_matrix=[[str(x) for x in G.row(i)] for i in range(8)]))
 return dict(systems=[s[-1] for s in systems],nested_transports=rows,scope='orientation changes exact permutation equivalence; general symmetric twists modular nullity upper bounds, not universal physical gauge equivalence; overlap maps not assumed invertible')
if __name__=='__main__':print(json.dumps(run(),indent=2))
