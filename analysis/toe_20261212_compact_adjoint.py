"""Lie-algebra origin of exceptional hopping: compact adjoint plus isotropy compression."""
import numpy as np
from itertools import product
from collections import deque
import sympy as sp
import json
from toe_20261212_exceptional_observability import modular_rank
def build(n):
 edges=[(i,i+1) for i in range(n-2)]+[(2,n-1)]
 G=2*np.eye(n,dtype=np.int64)
 for i,j in edges:G[i,j]=G[j,i]=-1
 L=np.tril(G,-1)+np.eye(n,dtype=int)
 S=set(tuple(v) for v in np.eye(n,dtype=int));q=deque(S)
 while q:
  v=np.array(q.popleft());w=G@v
  for i in range(n):
   z=v.copy();z[i]-=w[i];t=tuple(z)
   if t not in S:S.add(t);q.append(t)
 R=np.array(sorted(S));A=(R@G@R.T==1).astype(int);B=A*(1-2*(R@L@R.T%2))
 pos=[i for i,r in enumerate(R) if next(x for x in r if x)>0]
 ix={tuple(v):i for i,v in enumerate(R)}
 neg=[ix[tuple(-R[i])] for i in pos];P=R[pos];m=len(P)
 C=B[np.ix_(pos,pos)]+B[np.ix_(pos,neg)]
 O=B[np.ix_(pos,pos)]-B[np.ix_(pos,neg)]
 # In split real Chevalley algebra, ad(sum roots) on k is -C.
 # On p use unnormalized odd root pairs e_a-e_-a and simple Cartan.
 D=np.block([[np.zeros((n,n),int),2*P.T],[-P@G,-O]])
 metric=sp.diag(sp.Matrix(G),2*sp.eye(m))
 assert sp.Matrix(D).T*metric+metric*sp.Matrix(D)==sp.zeros(n+m)
 full=np.block([[np.zeros((n,n),int),R.T],[-R@G,-B]])
 # Direct construction from Lie bracket
 T=np.zeros_like(full)
 for b,beta in enumerate(R):
  T[:n,n+b]=beta
  T[n+b,:n]=-beta@G
  for alpha in R:
   if tuple(alpha+beta) in ix:
    a=ix[tuple(alpha+beta)]
    T[n+a,n+b]=(-1)**int(alpha@L@beta%2)
 assert np.array_equal(T,full)
 # Exact ranks from rational nullspace of small blocks (DomainMatrix).
 rk=lambda x:sp.polys.matrices.DomainMatrix.from_Matrix(sp.Matrix(x)).rank()
 ranks=[rk(x) for x in (C,O,D)]
 assert ranks[0]==modular_rank(C) and ranks[1]==modular_rank(O) and ranks[2]==modular_rank(D)
 z=[m-ranks[0],m-ranks[1],n+m-ranks[2]]
 # Verify mod2 root-pair labels distinct and exhaust q=1, with E7
 # central radical nonsingular omitted.
 labels={tuple(r%2) for r in P};assert len(labels)==m
 ns={v for v in product((0,1),repeat=n) if np.array(v)@L@np.array(v)%2}
 missing=ns-labels
 assert len(missing)==(1 if n==7 else 0)
 assert all(not (G@np.array(v)%2).any() for v in missing)
 # Compact centralizer minimum (sp4,su8,so16); full centralizer
 # minimal rank n implies regular element in complex E_n.
 assert z[0]>={6:4,7:7,8:8}[n]
 assert z[0]+z[2]>=n
 # Test congruence of root-kernel and full compact/p kernel.
 return dict(type='E'+str(n),root_pairs=m,compact_type={6:'sp(4)',7:'su(8)',8:'so(16)'}[n],
   compact_nullity=z[0],odd_root_nullity=z[1],full_isotropy_nullity=z[2],
   root_hopping_nullity=z[0]+z[1],full_adjoint_nullity=z[0]+z[2],
   mod2_nonsingular_count=len(ns),missing_labels=[list(v) for v in missing])
def run():
 rows=[build(n) for n in (6,7,8)]
 assert [x['root_hopping_nullity'] for x in rows]==[8,8,8]
 return dict(rows=rows,scope='specified cocycle and H=sum root generators in split real exceptional Lie algebra; compact adjoint plus odd-root compression; explains compact-rank contribution but not universal odd compression rank formula')
if __name__=='__main__':print(json.dumps(run(),indent=2))
