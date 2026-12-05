from itertools import combinations,permutations
import numpy as np
from scipy.optimize import milp,Bounds,LinearConstraint
from scipy.sparse import csr_matrix
E=list(combinations(range(15),2)); ei={e:i for i,e in enumerate(E)}
def v(i,j):
 k=(j-i)%15
 if k>7:return tuple(-a for a in v(j,i))
 return ((k>>1)&1,(k>>2)&1,(i+k)//15)
D={3:[],4:[],5:[]}
for n in D:
 for verts in combinations(range(15),n):
  a,*rest=verts
  for u in permutations(rest):
   if u[0]>u[-1]:continue
   cyc=(a,*u)
   edges=tuple(zip(cyc,cyc[1:]+cyc[:1]))
   if any(sum(w)%3 for w in zip(*(v(i,j) for i,j in edges))):
    D[n].append(tuple(ei[tuple(sorted(e))] for e in edges))
print({n:len(c) for n,c in D.items()},flush=True)
for m in (4,5,6):
 rows=[q for j in range(3,m) for q in D[j]]; b=np.array([m-len(q) for q in rows])
 ia=np.repeat(np.arange(len(rows)),[len(q) for q in rows]);ja=np.array(sum((list(q) for q in rows),[]))
 A=csr_matrix((np.ones(len(ja)),(ia,ja)),shape=(len(rows),105))
 for kind in ['cyclic','full']:
  if kind=='cyclic':
   cols = np.array([min(j-i,15-j+i)-1 for i,j in E])
   T=csr_matrix((np.ones(105),(np.arange(105),cols)),shape=(105,7))
  else:
   from scipy.sparse import eye
   T=eye(105,format='csr')
  d=T.shape[1]
  C=np.asarray(T.sum(axis=0)).ravel()
  for opt in (0,1):
   if kind=='cyclic' and opt==0:continue
   res=milp(C,integrality=np.ones(d)*opt, constraints=LinearConstraint(A@T,b,np.inf),
             bounds=Bounds(np.zeros(d),np.full(d,m-3)),options={'time_limit':15.0,'mip_rel_gap':0.0})
   if res.x is not None:
    x=np.rint(T@res.x).astype(int) if opt else T@res.x
    print(m,kind,opt,res.status,res.fun,getattr(res,'mip_dual_bound',None),[int(z) for z in x] if opt else np.round(res.x[:12],5),flush=True)
