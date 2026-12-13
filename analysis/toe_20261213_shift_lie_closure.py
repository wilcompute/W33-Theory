"""Exact Lie closure theorem for graph shift generators, path and triangle-tail tests."""
import numpy as np,itertools as it,json
from pathlib import Path
from collections import Counter
def B(n,i,j):
 I=np.eye(n,dtype=np.int64);return np.outer(I[i]+I[j],I[i]-I[j])
def closure(n,edges,p=1009):
 piv={};basis=[]
 def add(M):
  x=M.ravel().copy()%p
  for k,v in piv.items():x=(x-x[k]*v)%p
  nz=np.flatnonzero(x)
  if len(nz):
   k=int(nz[0]);x=x*pow(int(x[k]),-1,p)%p;piv[k]=x
   basis.append(x.reshape(n,n))
 for i,j in edges:add(B(n,i,j))
 k=0
 while k<len(basis):
  for j in range(k):add(basis[k]@basis[j]-basis[j]@basis[k])
  k+=1
 return len(basis)
rows=[]
for n in range(3,10):
 edges=[(i,i+1) for i in range(n-1)]
 O=np.array([[0 if i==j else ((-1)**(j-i-1) if i<j else -(-1)**(i-j-1)) for j in range(n)] for i in range(n)])
 I=np.eye(n,dtype=int);U=np.column_stack([I[i]+I[i+1] for i in range(n-1)])
 D=np.column_stack([I[i]-I[i+1] for i in range(n-1)])
 assert np.array_equal(O@U,D)
 # All shifts preserve U symplectic-transvection span, closed under bracket.
 assert all(np.array_equal(B(n,i,j).T@O+O@B(n,i,j),np.zeros((n,n),int)) for i,j in edges)
 r=closure(n,edges);s=closure(n,edges+[(0,2)])
 assert r==n*(n-1)//2 and s==n*(n-1)-1
 rows.append(dict(n=n,path_dimension=r,triangle_tail_dimension=s))
# Exhaustive connected nonbipartite simple graphs up to n=5; exact ranks via finite field.
def connected_nonbip(n,edges):
 a=[[] for _ in range(n)]
 for i,j in edges:a[i].append(j);a[j].append(i)
 c={0:0};q=[0];odd=False
 for i in q:
  for j in a[i]:
   if j not in c:c[j]=1-c[i];q.append(j)
   elif c[j]==c[i]:odd=True
 return len(q)==n and odd
checks={}
for n in [3,4,5]:
 allE=list(it.combinations(range(n),2));count=0
 for m in range(1<<len(allE)):
  ee=[e for i,e in enumerate(allE) if (m>>i)&1]
  if not connected_nonbip(n,ee):continue
  E=set(ee)
  if not any((a,b) in E and (a,c) in E and (b,c) in E for a,b,c in it.combinations(range(n),3)):continue
  assert closure(n,ee)==n*(n-1)-1
  count+=1
 checks[n]=count
# General connected graph containing triangle: proof by extension.
# Base triangle full algebra by exact rank 5 (upper bound). Suppose m-site S
# has all M with M1=0, tr M=0. Add z joined to v.
# x=q_S-q_z 1, z=q_z. Old M on x stabilizes 1 and has trace zero,
# contains sl(m-1) and E_0i. New B on x = (e_v-1)e_v^T,
# nonzero bottom-left column in basis (1, contrast space).
# Subtract old top-right and traceless lower block; bracket with H in
# sl(m-1) taking bottom-left column to itself isolates E_i0.
# Thus projected algebra sl(m). Kernel of projection is irreducible dual
# module of translations in z: either all or zero. If zero, Whitehead lemma
# makes translation a coboundary, yielding invariant covector nonzero on
# constant vector. But invariance of each B_e requires l_i+l_j=0, impossible
# on connected nonbipartite graph. Therefore full algebra.
n=1920
out=dict(path_and_triangle_tail_rows=rows,exhaustive_connected_triangle_containing_small_graph_counts=checks,
 odd_cycle_counterexample_5=closure(5,[(i,(i+1)%5) for i in range(5)]),
 native_graph_shift_Lie_dimension=n*(n-1)-1,
 native_graph_shift_Lie_algebra='sl(1919,R) semidirect R^1919 (on quotient by constant mode and its translation ideal)',
 scope='The native graph is connected and contains triangles; extension theorem applies to this particular scalar shift ansatz. The dimension counts algebraic generators, not independent physical constraints or a GR no-go. Modular ranks certify exact lower bounds matching proven upper bounds.')
print(json.dumps(out,indent=2))
(Path(__file__).resolve().parents[1]/'data'/'toe_20261213_shift_lie_closure.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
