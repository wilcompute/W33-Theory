"""Integral H1 certificate for the actual E8 gauge fiber; unit-pivot lattice elimination."""
from pathlib import Path
import collections,json
ns={'__file__':__file__};exec(Path(__file__).with_name('native_gauge_complex.py').read_text().split('# Base bipartite')[0],ns)
P,C,F,PC,CF,PF=[ns[k] for k in ('P','C','F','PC','CF','PF')]
np_,nc,nf=len(P),len(C),len(F)
E=[(p,np_+c) for c,ps in enumerate(PC) for p in ps];ei={x:i for i,x in enumerate(E)}
def adjlist(vs,es):
 ad={x:[] for x in vs}
 for a,b,i in es:ad[a].append((b,i,1));ad[b].append((a,i,-1))
 return ad
def tree(ad,root):
 paths={root:{}};todo=[root];used=set()
 while todo:
  u=todo.pop()
  for v,i,s in ad[u]:
   if v not in paths:
    paths[v]=dict(paths[u]);paths[v][i]=s;used.add(i);todo.append(v)
 return paths,used
basead=adjlist(range(np_+nc),[(a,b,i) for i,(a,b) in enumerate(E)])
paths,T=tree(basead,0);assert len(paths)==np_+nc
cotree=set(range(len(E)))-T;N=len(cotree);assert N==3016
R={};pending=[];cycles=0;maxentry=1
def reduce(z):
 global maxentry
 while z:
  # triangular unit pivots; if nonunit leading store, or use different unit after full reduction.
  k=max(z)
  if k not in R:break
  e=z[k]
  for j,c in R[k].items():
   v=z.get(j,0)-e*c
   if v:z[j]=v;maxentry=max(maxentry,abs(v))
   else:z.pop(j,None)
 return z
def insert(z):
 z=reduce(z)
 if not z:return True
 k=max(z);v=z[k]
 if abs(v)==1:R[k]={i:c*v for i,c in z.items()};return True
 pending.append(z);return False
for f in range(nf):
 vs=PF[f]+[np_+c for c in CF[f]]
 es=[(p,np_+c,ei[p,np_+c]) for c in CF[f] for p in PC[c]]
 path,t=tree(adjlist(vs,es),vs[0]);assert len(path)==14
 for a,b,i in es:
  if i in t:continue
  z=collections.Counter(path[a]);z[i]+=1
  for j,e in path[b].items():z[j]-=e
  z={j:e for j,e in z.items() if e and j in cotree};cycles+=1
  insert(z)
# Retry any non-unit rows after newer unit pivots.
for z in pending[:]:insert(z)
assert len(R)==N,(len(R),N,len(pending))
assert set(R)==cotree
print(json.dumps({'base_vertices':np_+nc,'base_edges':len(E),'cotree_rank':N,'oriented_cycles':cycles,'unit_pivot_rank':len(R),'nonunit_remainders_seen':len(pending),'max_intermediate_abs':maxentry,'H1_integer':'0','smith_invariants_one':N,'scope':'augmented star complex deformation retracts to coned rank-selected incidence complex'},indent=2))
