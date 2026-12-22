"""Exact interchange/exclusion gap control on actual m=2 mediated polar graph."""
from pathlib import Path
import itertools,json,math
import numpy as np
from scipy.sparse import coo_matrix,diags
from scipy.sparse.linalg import eigsh
# rank2 cell complementary rook graph: 9 flags; six triangle centers via anti-diagonal coordinates
flags=list(itertools.product(range(3),repeat=2));N=len(flags)
def edge(v,w):return all(a!=b for a,b in zip(v,w))
tri=[t for t in itertools.combinations(range(N),3) if all(edge(flags[i],flags[j]) for i,j in itertools.combinations(t,2))]
assert len(tri)==6
# also one reference leaf per flag (rank2 each frame belongs to one cell)
edges=[(i,N+j) for j,t in enumerate(tri) for i in t]+[(i,N+len(tri)+i) for i in range(N)]
n=2*N+len(tri)
def gap(S,trans):
 K=[];V=[];idx={a:i for i,a in enumerate(S)}
 for i,a in enumerate(S):
  d=0
  for u,v in edges:
   b=trans(a,u,v)
   if b==a:continue
   K.append((i,idx[b]));V.append(-1.);d+=1
  K.append((i,i));V.append(float(d))
 row,col=zip(*K);H=coo_matrix((V,(row,col)),shape=(len(S),len(S))).tocsr()
 assert (H-H.T).nnz==0 and np.all(np.asarray(H.sum(axis=1)).ravel()==0)
 E=np.sort(eigsh(H,k=3,which='SA',tol=1e-10,return_eigenvectors=False));assert abs(E[0])<1e-8;return float(E[1])
def transmask(a,u,v):
 return a^((1<<u)|(1<<v)) if ((a>>u)^(a>>v))&1 else a
res=[]
for k in [1,2,3]:
 S=[sum(1<<i for i in p) for p in itertools.combinations(range(n),k)]
 e=gap(S,transmask);res.append({'type':'binary','particles':k,'dimension':len(S),'gap':e})
 if k>1:assert abs(e-res[0]['gap'])<1e-8
# one red, one blue and all remaining sites empty
def transpair(a,u,v):return tuple(v if x==u else u if x==v else x for x in a)
S=list(itertools.permutations(range(n),2));e=gap(S,transpair);assert abs(e-res[0]['gap'])<1e-8
res.append({'type':'two-colors','particles':2,'dimension':len(S),'gap':e})
print(json.dumps({'vertices':n,'edges':len(edges),'tests':res},indent=2))
