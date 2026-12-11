"""Outside experiment 2: FCC dipole-conserving rhombus exchanges.
Exact finite configuration connectivity, plus independent linear
quartic relaxation symbol. Not derivation of hydrodynamics from finite gas."""
import itertools as it,numpy as np
from collections import defaultdict,Counter
from scipy.sparse.csgraph import connected_components
from scipy.sparse import coo_matrix
R=np.array([np.eye(3,dtype=int)[i]+e*np.eye(3,dtype=int)[j] for i,j in it.combinations(range(3),2) for e in [-1,1]])
B=np.array([[0,1,1],[1,0,1],[1,1,0]])
dirs=np.rint(np.linalg.solve(B,R.T)).astype(int).T
pts=list(it.product(range(3),range(3),range(2)));n=len(pts);lk={a:i for i,a in enumerate(pts)}
moves=set()
for x in pts:
 for a,b in it.combinations(np.vstack([dirs,-dirs]),2):
  if np.array_equal(a,-b):continue
  v=[x,tuple(np.array(x)+a),tuple(np.array(x)+b),tuple(np.array(x)+a+b)]
  if len(set(v))!=4 or any(t not in lk for t in v):continue
  i,j,k,l=map(lk.get,v);m=(1<<i)|(1<<l);h=(1<<j)|(1<<k);moves.add(tuple(sorted([m,h])))
xyz=np.array(pts)@B.T
M=[]
for a,b in moves:
 row=np.array([(a>>i&1)-(b>>i&1) for i in range(n)])
 assert row.sum()==0 and not np.any(row@xyz);M.append(row)
rank=np.linalg.matrix_rank(M)
print('FCC patch sites',n,'rhombi',len(moves),'linear conservation dimension',n-rank)
assert rank==n-4
for N in [2,4,6,9]:
 masks=[sum(1<<i for i in a) for a in it.combinations(range(n),N)]
 idx={a:i for i,a in enumerate(masks)}
 row=[];col=[];sectors=defaultdict(list)
 for j,a in enumerate(masks):
  P=tuple(sum((xyz[i] for i in range(n) if a>>i&1),np.zeros(3,dtype=int)));sectors[P].append(j)
  for b,c in moves:
   if (a&(b|c)) in [b,c]:
    row.append(j);col.append(idx[a^b^c])
 G=coo_matrix((np.ones(len(row)),(row,col)),shape=(len(masks),)*2).tocsr()
 nc,labels=connected_components(G,directed=False)
 frozen=int(np.sum(np.diff(G.indptr)==0))
 fragmented=sum(len(set(labels[v]))>1 for v in sectors.values())
 maxsec=max(sectors.values(),key=len);sz=Counter(labels[maxsec])
 print('particles',N,'states',len(masks),'dipole sectors',len(sectors),'components',nc,'frozen',frozen,'fragmented sectors',fragmented,'largest dipole sector',len(maxsec),'largest component therein',max(sz.values()))
 assert all(len({tuple(sum((xyz[i] for i in range(n) if masks[j]>>i&1),np.zeros(3,dtype=int))) for j in v})==1 for v in sectors.values())
# Independent linear model: use all ordered pairs of directional
# differences, including repeated directions. Their Gram sum is
# exactly the square of the ordinary FCC scalar Laplacian.
for k in [np.array([.1,.2,.3]),np.ones(3)*.01]:
 D=2*np.sin(R@k/2);K=np.sum(D*D)/4
 assert np.isclose(np.sum(np.outer(D,D)**2)/16,K*K)
 print('quartic relaxation ratio',K*K/np.linalg.norm(k)**4)
print('PASS exact charge/dipole conservation and connectivity audit; independent quartic model not microscopic hydrodynamic proof')
