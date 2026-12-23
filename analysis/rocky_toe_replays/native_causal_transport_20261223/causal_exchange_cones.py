"""Cycle-ratio causal cones of actual native triangular cover port dependencies."""
from selector_functions import *
from fractions import Fraction as F
from collections import Counter
import math
D={1:(1,0),2:(0,1),3:(1,1),4:(-1,-1),5:(0,-1),6:(-1,0)}
def graph(mask):
 L=[[(i+a)%7 for a in (base if not(mask>>i&1) else (base[0],)+base[:0:-1])] for i in range(7)]
 A=[[] for _ in edges];shift={}
 for v,ports in enumerate(L):
  for a,b in zip(ports,ports[1:]+ports[:1]):
   e,f=eid(v,a),eid(v,b);assert (e,f) not in shift
   d=D[(a-v)%7];q=D[(b-v)%7];shift[e,f]=(q[0]-d[0],q[1]-d[1]);A[e].append(f)
 assert all(len(a)==2 for a in A)
 for root in range(21):
  seen={root};todo=[root]
  for v in todo:
   for w in A[v]:
    if w not in seen:seen.add(w);todo.append(w)
  assert len(seen)==21
 cycles=[]
 def dfs(start,u,path,seen):
  for v in A[u]:
   if v==start:cycles.append(path[:])
   elif v>start and not (seen>>v&1):dfs(start,v,path+[v],seen|(1<<v))
 for e in range(21):dfs(e,e,[e],1<<e)
 return L,cycles,shift
def hull(points):
 p=sorted(set(points))
 def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
 lo=[];hi=[]
 for x in p:
  while len(lo)>=2 and cross(lo[-2],lo[-1],x)<=0:lo.pop()
  lo.append(x)
 for x in reversed(p):
  while len(hi)>=2 and cross(hi[-2],hi[-1],x)<=0:hi.pop()
  hi.append(x)
 return lo[:-1]+hi[:-1]
def norm2(p):return p[0]*p[0]+p[1]*p[1]-p[0]*p[1]
def printp(p):return [str(a) for a in p]
def run(mask):
 L,cs,shift=graph(mask);V=[];seq=[]
 for c in cs:
  z=list(zip(c,c[1:]+c[:1]));d=tuple(sum(shift[e][i] for e in z) for i in range(2))
  assert all(v%2==0 for v in d)
  d=tuple(v//2 for v in d)
  assert (d[0]+2*d[1])%7==0
  V.append((F(d[0],len(c)),F(d[1],len(c))));seq.append((c,z,d))
 H=hull(V);assert max(map(norm2,H))<=F(1,4)
 # repeated directed-cycle causal transport velocities, integer winding on original torus.
 rg,_,live=states(mask);times=Counter();throughput_hulls=Counter();witness={}
 for z in live:
  s=rank(L,p[z]);assert s
  ds=[sum(s[b]<s[a] for a,b in es) for _,es,d in seq]
  assert min(ds)>0
  ratios=[F(len(c),k) for (c,_,_),k in zip(seq,ds)]
  t=max(ratios);times[str(t)]+=1
  # max winding per round delay; physical propagation bound along causal path.
  vh=hull([(F(d[0],k),F(d[1],k)) for (_,_,d),k in zip(seq,ds)])
  key=tuple(tuple(str(t) for t in v) for v in vh);throughput_hulls[key]+=1
  if str(t) not in witness:
   i=ratios.index(t);witness[str(t)]={'pointers':p[z].tolist(),'critical_cycle_edge_indices':seq[i][0],'round_winding':ds[i],'physical_displacement':seq[i][2],'rank':s}
 return {'mask':mask,'simple_directed_cycles':len(cs),'cycle_length_histogram':dict(Counter(len(c) for c in cs)),'nonzero_spatial_winding_cycles':sum(d!=(0,0) for _,_,d in seq),'causal_step_velocity_hull':[printp(v) for v in H],'max_velocity_squared_triangular_metric':str(max(map(norm2,H))),'central_symmetry_of_hull':all(tuple(-x for x in v) in H for v in H),'period_throughput_histogram':dict(times),'round_velocity_hulls':[{'hull':list(a),'pointer_count':n} for a,n in throughput_hulls.items()],'period_witnesses':witness}
print(json.dumps([run(m) for m in [0,7,11]],indent=2))
