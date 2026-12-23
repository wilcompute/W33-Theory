"""Live native orientation schedules and data holonomy from locally enabled exchanges."""
import json,numpy as np
from pathlib import Path
from collections import Counter,deque
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
N=6**7;P=6**np.arange(7);x=np.arange(N,dtype=np.int64);p=(x[:,None]//P)%6
base=(1,3,2,6,4,5);edges=[(i,j) for i in range(7) for j in range(i+1,7)]
D=2**21
def analyse(mask):
 L=[[(i+a)%7 for a in (base if not(mask>>i&1) else (base[0],)+base[:0:-1])] for i in range(7)]
 inv=[{j:k for k,j in enumerate(row)} for row in L]
 src=[];dst=[];out=np.zeros(N,np.int8)
 for i,j in edges:
  a,b=inv[i][j],inv[j][i];idx=np.flatnonzero((p[:,i]==a)&(p[:,j]==b));out[idx]+=1
  src.extend(idx.tolist());dst.extend((idx+P[i]*(1 if a<5 else -5)+P[j]*(1 if b<5 else -5)).tolist())
 G=csr_matrix((np.ones(len(src),np.int8),(src,dst)),shape=(N,N));R=G.T.tocsr()
 dead=np.zeros(N,bool);roots=np.flatnonzero(out==0);dead[roots]=True;q=deque(roots.tolist())
 while q:
  z=q.popleft()
  for k in R.indices[R.indptr[z]:R.indptr[z+1]]:
   if not dead[k]:dead[k]=True;q.append(int(k))
 live=np.flatnonzero(~dead);g=G[live][:,live];num,labs=connected_components(g,directed=True,connection='strong')
 def elig(v,remaining):
  return [e for e in remaining if L[e[0]][v[e[0]]]==e[1] and L[e[1]][v[e[1]]]==e[0]]
 def round_from(state,reverse=False):
  v=list(map(int,p[state]));remaining=list(edges);path=[]
  while remaining:
   e=elig(v,remaining);assert e
   a,b=e[-1 if reverse else 0];remaining.remove((a,b));v[a]=(v[a]+1)%6;v[b]=(v[b]+1)%6;path.append((a,b))
  assert v==list(p[state])
  return path
 def gates(path):
  perm=np.arange(7);A=np.eye(7,dtype=np.int64);B=np.zeros((7,7),dtype=np.int64)
  for a,b in path:
   perm[[a,b]]=perm[[b,a]]
   # (I+i S) action; all other coordinates fixed by swap.
   ind=np.arange(7);ind[[a,b]]=ind[[b,a]]
   A,B=A-B[ind],B+A[ind]
  return perm,A,B
 def typ(perm):
  done=set();ls=[]
  for a in range(7):
   if a in done:continue
   n=0
   while a not in done:done.add(a);n+=1;a=int(perm[a])
   ls.append(n)
  return tuple(sorted(ls))
 hist=Counter();matrix={};strongest=None;maxden=0;ent_count=0
 for state,l in zip(live,labs):
  perms,A,B=gates(round_from(state));p2,A2,B2=gates(round_from(state,True));assert np.array_equal(perms,p2) and np.array_equal(A,A2) and np.array_equal(B,B2)
  assert np.array_equal(A.T@A+B.T@B,D*np.eye(7,dtype=np.int64)) and np.all(A.T@B-B.T@A==0)
  typ0=typ(perms);hist[','.join(map(str,typ0))]+=1
  if int(l) in matrix:assert matrix[int(l)]==typ0
  else:matrix[int(l)]=typ0
  prob=A*A+B*B
  # Linear entropy of any one-site partition of a one-excitation output =2 p(1-p).
  v=prob*(D-prob);m=int(v.max())
  if m:ent_count+=1
  if m>maxden:
   maxden=m;row,col=np.unravel_index(v.argmax(),v.shape);strongest={'initial_pointers':p[state].tolist(),'input_site':int(col),'output_prob_numerators':prob[:,col].tolist(),'denominator':D,'site':int(row),'max_single_site_linear_entropy':2*m/(D*D),'exchange_order':round_from(state)}
 return {'mask':mask,'live':len(live),'SCC_cycle_types':dict(Counter(','.join(map(str,t)) for t in matrix.values())),'pointer_cycle_types':dict(hist),'entangling_pointer_states':ent_count,'largest_entanglement_witness':strongest,'exact_unitary_checks':len(live),'opposite_order_checks':len(live)}
out=[analyse(11),analyse(7)]
print(json.dumps(out,indent=2))
