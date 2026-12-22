"""Unweighted bounded-degree polar exchange mediation, with explicit MGG cores."""
from pathlib import Path
import math,itertools,json,collections
import numpy as np
from scipy.sparse import coo_matrix,eye,diags
from scipy.sparse.linalg import eigsh
ns={'__file__':__file__};exec(Path(__file__).with_name('polar_recursion.py').read_text().split('rows=[]')[0],ns)
binary=ns['binary']
delta=8-5*math.sqrt(2)
def core(n):
 ed=[]
 for x in range(n):
  for y in range(n):
   a=x*n+y
   for z,w in [((x+2*y)%n,y),((x+2*y+1)%n,y),(x,(y+2*x)%n),(x,(y+2*x+1)%n)]:
    ed.append((a,z*n+w))
 return ed
def lap(n,edges):
 row=[a for x,y in edges for a in [x,y]];col=[a for x,y in edges for a in [y,x]]
 A=coo_matrix((np.ones(len(row)),(row,col)),shape=(n,n)).tocsr();deg=np.asarray(A.sum(axis=1)).ravel()
 return diags(deg)-A,deg
def gap(H):
 v=eigsh(H,k=3,which='SA',return_eigenvectors=False,tol=1e-8,ncv=40);v=np.sort(v);assert abs(v[0])<1e-6;return float(v[1])
def run(m):
 L,Q,B=binary(m);F=sorted(L[m-1]);C=sorted(L[m-2]);r=2**(m-1)-1
 frames=[set(f) for f in F];cells=[set(c) for c in C]
 flags=[];refs=[[] for f in F];edges=[];triangles=[]
 for c,U in enumerate(cells):
  v=[i for i,f in enumerate(frames) if U<=f];assert len(v)==9
  ids=list(range(len(flags),len(flags)+9))
  flags.extend((f,c) for f in v)
  for i,f in zip(ids,v):refs[f].append(i)
  p=[next(x for x in frames[f] if x not in U) for f in v]
  tri=[list(t) for t in itertools.combinations(range(9),3) if all(B(p[i],p[j]) for i,j in itertools.combinations(t,2))]
  assert len(tri)==6 and all(sum(i in t for t in tri)==2 for i in range(9))
  triangles.extend([ids[i] for i in t] for t in tri)
 assert set(map(len,refs))=={r}
 N=len(flags);M=len(triangles);G=len(refs);n=math.ceil(math.sqrt(r));P=n*n;assert P<=2*r
 for j,t in enumerate(triangles):
  edges.extend((i,N+j) for i in t)
 # star comparator
 st=edges+[(i,N+M+j) for j,t in enumerate(refs) for i in t]
 K,degree=lap(N+M+G,st);stgap=gap(K)
 g=1-math.sqrt(2*(r-1)/(3*r));assert stgap>=g/3-1e-7
 # bounded core construction
 co=core(n);Qcore,dd=lap(P,co);assert np.all(dd==8)
 # reference flags attach once per unique core node
 be=edges.copy()
 for j,t in enumerate(refs):
  base=N+M+j*P
  be.extend((base+a,base+b) for a,b in co)
  be.extend((i,base+l) for l,i in enumerate(t))
 NN=N+M+G*P;H,deg=lap(NN,be)
 assert max(deg)<=9 and min(deg)>=3
 bound=1/(38/(3*delta*g)+20/delta+2/3)
 egap=gap(H);assert egap>=bound-1e-7
 return {'rank':m,'flags':N,'reference_ports':r,'core_nodes_per_frame':P,'star_gap':stgap,'star_bound':g/3,'bounded_states':NN,'degree_max':int(max(deg)),'bounded_gap':egap,'bounded_gap_bound':bound,'core_gap':gap(Qcore)}
rows=[run(3),run(4)]
print(json.dumps({'ranks':rows,'MGG_theorem_gap':delta,'rank_uniform_bounded_gap':1/(38/(3*delta*(1-math.sqrt(2/3)))+20/delta+2/3)},indent=2))
