"""Recover E8 projective orthogonality from W33 incidence only.
Uses earlier explicit lift only as independent comparison, not to
construct the native adjacency."""
import numpy as np,itertools as it
from toe_20261211_stabilizer_e8_120_equivariant_lift import P,A,L,F,part,pidx,roots
from collections import Counter
# Map each point's four local lines into those through a noncollinear
# point q by the unique GQ projection, then transport 2+2 partitions.
at=[[j for j,l in enumerate(L) if p in l] for p in range(40)]
labels=[]
for pair in part:
 p,a,b=F[pair[0]];c,d=[i for i in at[p] if i not in [a,b]]
 labels.append((p,tuple(sorted([tuple(sorted([a,b])),tuple(sorted([c,d]))]))))
ix={x:i for i,x in enumerate(labels)}
def project(p,q):
 assert p!=q and not A[p,q]
 g={}
 for a in at[p]:
  x=[x for x in L[a] if A[x,q]]
  assert len(x)==1
  b=[b for b in at[q] if x[0] in L[b]]
  assert len(b)==1;g[a]=b[0]
 assert len(set(g.values()))==4
 return g
N=np.zeros((120,120),int)
for i,(p,f) in enumerate(labels):
 for q in range(40):
  if p==q:continue
  if A[p,q]:
   N[i,[j for j,(r,t) in enumerate(labels) if r==q]]=1
  else:
   g=project(p,q);t=tuple(sorted(tuple(sorted(g[a] for a in b)) for b in f))
   N[i,ix[q,t]]=1
assert np.array_equal(N,N.T) and np.all(N.sum(1)==63)
D=roots@roots.T
print('native adjacency mismatch vs E8 orthogonality',np.count_nonzero(N!=(D==0)))
assert np.array_equal(N,D==0)
assert np.array_equal(N@N,27*np.eye(120,dtype=int)-6*N+36*np.ones((120,120),int))
print('native 120-line SRG(120,63,30,36), eig multiplicity',Counter(np.rint(np.linalg.eigvalsh(N)).astype(int)))
# No signed inner products needed to construct projector Gram:
# Q_i=u_i u_i^T, tr(Q_i Q_j)=0 or1/4. rank36 = Sym² R8.
K=(np.ones_like(N)-N+3*np.eye(120,dtype=int))/4
assert np.allclose(K,D**2/64)
ev=np.linalg.eigvalsh(K);print('rank-one tensor Gram spectrum',Counter(np.round(ev,9)))
assert np.linalg.matrix_rank(K)==36
print('PASS exact incidence-only E8 root-line orthogonality and quadratic tensor Gram')
