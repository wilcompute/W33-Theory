"""Compile a single parity-memory exchange tick into number-conserving pair swaps."""
import itertools as it,json
from collections import deque
import numpy as np
states=list(it.product(range(3),range(3),range(2)));idx={x:i for i,x in enumerate(states)}
# physical bank = bus qutrit and memory bit (gap twice qutrit gap).
bank=[(0,0),(1,0),(2,0),(0,1),(1,1),(2,1)]
ma={(0,2):(1,1),(2,2):(1,4),(1,2):(0,4),
    (0,1):(1,0),(0,4):(1,2),(2,1):(1,3),(2,4):(1,5),
    (1,1):(0,2),(1,4):(2,2)}
target={idx[(s,*bank[m])]:idx[(t,*bank[n])] for (s,m),(t,n) in ma.items()}
energies=[sum([x[0],x[1],2*x[2]]) for x in states]
def gates(edges):
 out=[]
 dims=[3,3,2];gaps=[1,1,2]
 for a,b in edges:
  vals=list(it.product(range(dims[a]),range(dims[b])))
  for x,y in it.combinations(vals,2):
   if x[0]*gaps[a]+x[1]*gaps[b]!=y[0]*gaps[a]+y[1]*gaps[b]:continue
   perm=[]
   for v in states:
    w=list(v);p=(v[a],v[b])
    if p==x:w[a],w[b]=y
    elif p==y:w[a],w[b]=x
    perm.append(idx[tuple(w)])
   assert all(energies[i]==energies[j] for i,j in enumerate(perm))
   out.append((f"{a}{b}:{x}<->{y}",bytes(perm)))
 return out

def search(edges):
 gs=gates(edges);start=bytes(range(18));parent={start:None};Q=deque([start]);hit=None
 while Q:
  p=Q.popleft()
  if all(p[i]==j for i,j in target.items()) and hit is None:hit=p
  for j,(name,g) in enumerate(gs):
   nxt=bytes(g[a] for a in p)
   if nxt not in parent:parent[nxt]=(p,j);Q.append(nxt)
 if hit is None:return dict(edges=edges,generators=len(gs),group_order=len(parent),reachable=False)
 path=[];p=hit
 while parent[p] is not None:
  p,j=parent[p];path.append(j)
 path=path[::-1];p=start
 for j in path:p=bytes(gs[j][1][a] for a in p)
 assert p==hit and all(p[i]==j for i,j in target.items())
 for s in range(3):
  b=idx[(s,2,0)]
  assert p[p[b]]==b
 return dict(edges=edges,generators=len(gs),group_order=len(parent),reachable=True,shortest_gates=len(path),sequence=[gs[j][0] for j in path],full_permutation=list(p))
res=[search([(0,1),(1,2)]),search([(0,1),(0,2),(1,2)])];print(json.dumps(dict(energy_shells={str(k):energies.count(k) for k in sorted(set(energies))},cases=res),indent=2))
