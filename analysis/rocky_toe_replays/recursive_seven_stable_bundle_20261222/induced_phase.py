import itertools,json,numpy as np
from collections import Counter
from native_graph import graph
rows=[]
for q in [3,5,7]:
 A=graph(q);adj=abs(A)>0;N=len(A)
 cliques=set()
 for a,b in itertools.combinations(range(N),2):
  if adj[a,b]:cliques.add(tuple(sorted([a,b]+list(np.flatnonzero(adj[a]&adj[b])))))
 C=sorted(cliques);assert len(C)==N and all(len(c)==q+1 for c in C)
 B=np.zeros((N,N),np.int64);F=B.copy()
 for i,j in itertools.combinations(range(N),2):
  a,b=C[i],C[j]
  if set(a)&set(b):continue
  perm=[next(k for k,y in enumerate(b) if adj[x,y]) for x in a]
  assert len(set(perm))==q+1
  phase=np.prod([A[x,b[k]] for x,k in zip(a,perm)])
  assert abs(phase.imag)<1e-9 and abs(abs(phase.real)-1)<1e-9
  B[i,j]=B[j,i]=int(phase.real)
  F[i,j]=F[j,i]=B[i,j]*(-1)**sum(perm[a]>perm[b] for a in range(q+1) for b in range(a+1,q+1))
 def stats(M):
  g=np.zeros(N,dtype=int);g[0]=1;queue=[0]
  for a in queue:
   for b in np.flatnonzero(M[a]):
    v=g[a]*M[a,b]
    if not g[b]:g[b]=v;queue.append(int(b))
    else:assert g[b]==v
  assert len(queue)==N and np.array_equal(g[:,None]*M*g[None,:],abs(M))
  ev=np.linalg.eigvalsh(M);e=[]
  for x in ev:
   if e and abs(x-e[-1][0])<1e-6:e[-1][1]+=1
   else:e.append([float(x),1])
  # Count triangular phases via trace M³ and unsigned comparator
  t=int(np.trace(abs(M)@abs(M)@abs(M))//6);diff=int(np.trace(M@M@M)//6)
  return dict(spectrum=e,triangles_plus=(t+diff)//2,triangles_minus=(t-diff)//2,rank=int(np.linalg.matrix_rank(M.astype(float),tol=1e-8)),gauge_trivial=True)
 rows.append(dict(q=q,N=N,boson=stats(B),fermion=stats(F),unsigned=stats(abs(B))))
 
print(json.dumps(rows,indent=2))
