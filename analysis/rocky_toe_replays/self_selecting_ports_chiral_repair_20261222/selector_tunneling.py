import numpy as np,itertools,json
from fractions import Fraction
from collections import Counter
from native_graph import graph
A=graph(3);D=A/(4*np.sqrt(3));N=len(A);adj=abs(A)>0
g=np.full(N,-1,int);g[0]=0;queue=[0]
for a in queue:
 for b in np.flatnonzero(A[a]):
  val=(g[a]+1-int(abs(A[a,b].imag)))%2
  if g[b]<0:g[b]=val;queue.append(b)
  else:assert g[b]==val
A=A*(1j**(g[None,:]-g[:,None]));assert np.max(abs(A.real))==0
J=A.imag.astype(np.int64);X2=-J@J
B=(X2-12*np.eye(N,dtype=np.int64))//4
assert np.array_equal(X2,12*np.eye(N,dtype=np.int64)+4*B)
assert np.max(abs(B))<=1
I=np.eye(N,dtype=np.int64);zeros=np.zeros((N,N),np.int64)
# Ring Q(sqrt(-3)): real integer coefficients times a common denominator.
P=(3*I+B,-J);R=(3*I+B,J);Z=(9*I-B,zeros)
def add(U,V):return (U[0]+V[0],U[1]+V[1])
def scale(a,U):return (a*U[0],a*U[1])
def mul(U,V):return (U[0]@V[0]-3*U[1]@V[1],U[0]@V[1]+U[1]@V[0])
def prod(*M):
 out=M[0]
 for m in M[1:]:out=mul(out,m)
 return out
def tr(U):
 imag=np.trace(U[1],axis1=-2,axis2=-1)
 assert np.all(imag==0)
 return np.trace(U[0],axis1=-2,axis2=-1)
W=add(scale(-4,Z),scale(-1,R));X=add(scale(-8,Z),scale(-1,R));Y=add(scale(-16,Z),scale(-1,R))
def c3(s):
 ix=np.ix_(s,s)
 p,w,x=[tuple(z[ix] for z in U) for U in (P,W,X)]
 return Fraction(int(tr(add(prod(p,w,w),prod(p,p,x)))),55296)
cliques=set()
for a,b in itertools.combinations(range(N),2):
 if adj[a,b]:cliques.add(tuple(sorted([a,b]+list(np.flatnonzero(adj[a]&adj[b])))))
assert len(cliques)==40 and all(len(c)==4 for c in cliques)
cliques=sorted(cliques);gap0=Fraction(3,16);hist=Counter();pairs=Counter();histories=0
for C,F in itertools.combinations(cliques,2):
 common=set(C)&set(F);pairs[len(common)]+=1
 if common:
  assert len(common)==1
  assert all(not adj[a,b] for a in set(C)-common for b in set(F)-common)
  continue
 targets=[tuple(b for b in F if adj[a,b]) for a in C]
 assert all(len(t)==1 for t in targets) and len(set(t[0] for t in targets))==4
 targets=[t[0] for t in targets]
 coeff=Fraction(0)
 for order in itertools.permutations(range(4)):
  state=set(C);cost=Fraction(1)
  for i in order[:3]:
   state.remove(C[i]);state.add(targets[i])
   delta=c3(sorted(state))-gap0
   assert delta>0
   cost*=delta
  coeff+=1/cost;histories+=1
 hist[str(coeff)]+=1
print(json.dumps(dict(cliques=len(cliques),pairs_by_intersection=dict(pairs),disjoint_shortest=4,intersecting_shortest=6,all_disjoint_shortest_histories=histories,leading_tunneling_coefficient=dict(hist)),indent=2))
