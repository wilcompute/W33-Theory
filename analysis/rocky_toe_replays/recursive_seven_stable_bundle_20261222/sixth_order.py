import numpy as np,itertools,json
from collections import defaultdict,deque,Counter
from fractions import Fraction as Q
from functools import lru_cache
from native_graph import graph
A=graph(3);N=len(A);adj=abs(A)>0
g=np.full(N,-1,int);g[0]=0;qq=[0]
for a in qq:
 for b in np.flatnonzero(A[a]):
  val=(g[a]+1-int(abs(A[a,b].imag)))%2
  if g[b]<0:g[b]=val;qq.append(b)
  else:assert g[b]==val
A=A*(1j**(g[None,:]-g[:,None]));assert np.max(abs(A.real))==0
J=A.imag.astype(np.int64)
neighbors=[list(map(int,np.flatnonzero(adj[a]))) for a in range(N)]
C=sorted({tuple(sorted([a,b]+list(np.flatnonzero(adj[a]&adj[b])))) for a,b in itertools.combinations(range(N),2) if adj[a,b]})
mask=lambda s:sum(1<<int(i) for i in s)
CL={mask(s) for s in C}
def bits(s):
 while s:
  a=(s&-s).bit_length()-1;yield a;s^=1<<a
def step(s):
 for a in bits(s):
  for b in neighbors[a]:
   if s>>b&1==0:yield s^(1<<a)^(1<<b),a,b
start=mask(C[0]);targets=[mask(c) for c in C if len(set(c)&set(C[0]))==1]
dist={start:0};queue=[start]
for s in queue:
 d=dist[s]
 if d==6:continue
 for t,_,_ in step(s):
  if t not in dist:dist[t]=d+1;queue.append(t)
assert all(dist[t]==6 for t in targets)
X2=-J@J;I=np.eye(N,dtype=np.int64);B=(X2-12*I)//4
Z=(9*I-B,np.zeros((N,N),np.int64));P=(3*I+B,-J);R=(3*I+B,J)
def add(U,V):return (U[0]+V[0],U[1]+V[1])
def scale(a,U):return (a*U[0],a*U[1])
def mul(U,V):return (U[0]@V[0]-3*U[1]@V[1],U[0]@V[1]+U[1]@V[0])
W=add(scale(-4,Z),scale(-1,R));X=add(scale(-8,Z),scale(-1,R))
@lru_cache(None)
def delta(s):
 a=list(bits(s));ix=np.ix_(a,a);p,w,x=[tuple(z[ix] for z in U) for U in (P,W,X)]
 V=add(mul(mul(p,w),w),mul(mul(p,p),x));assert np.trace(V[1])==0
 d=Q(int(np.trace(V[0])),55296)-Q(3,16);assert d>0
 return d
@lru_cache(None)
def calc(s):
 if s==start:return 1,Q(1),Q(1),Q(1)
 d=dist[s]
 if s in CL and s not in targets:return 0,Q(0),Q(0),Q(0)
 n=0;u=b=f=Q(0)
 for t,a,z in step(s):
  if dist.get(t)!=d-1:continue
  # forward previous t -> s hop z -> a; A_{a,z}=i J[a,z].
  nn,uu,bb,ff=calc(t)
  sign=int(J[a,z]);par=(-1)**((t&(((1<<max(a,z))-1)^((1<<(min(a,z)+1))-1))).bit_count())
  n+=nn;u+=uu;b+=bb*sign;f+=ff*sign*par
 if s not in targets:
  D=delta(s);u/=D;b/=D;f/=D
 return n,u,b,f
# Gauge-fix the existing fourth-order complement adjacency in the very same base convention.
Cg=[mask(c) for c in C]
def fourth(a,b,fermion):
 tar=[next(k for k,y in enumerate(b) if adj[x,y]) for x in a]
 val=int(np.prod([J[y,b[k]] for y,k in zip(a,tar)]))
 if fermion:val*=(-1)**sum(tar[i]>tar[j] for i in range(4) for j in range(i+1,4))
 return val
gauges=[]
for fer in [False,True]:
 gg={start:1};qque=[0]
 for i in qque:
  for j in range(len(C)):
   if Cg[i]&Cg[j]:continue
   val=gg[Cg[i]]*fourth(C[i],C[j],fer)
   if Cg[j] not in gg:gg[Cg[j]]=val;qque.append(j)
   else:assert gg[Cg[j]]==val
 gauges.append(gg)
rows=[]
for t in targets:
 n,u,b,f=calc(t)
 # i^6 = -1, convert phase product sign.
 rows.append(dict(target=list(bits(t)),histories=n,unsigned=str(u),magnetic_boson=str(-b),magnetic_fermion=str(-f),boson_in_fourth_gauge=str(-b*gauges[0][t]),fermion_in_fourth_gauge=str(-f*gauges[1][t])))
print(json.dumps(dict(reached=len(dist),targets=len(targets),denominators=delta.cache_info().currsize,dp=calc.cache_info().currsize,rows=rows),indent=2))
