"""Local Z_N divergence realization, neutral transfers, and exact pair activation barriers."""
from pathlib import Path
from collections import Counter,deque
import itertools,json,math,numpy as np
ns={'__file__':__file__}
exec(Path(__file__).with_name('augmented_hodge.py').read_text().split('# Sparse numerical')[0],ns)
N=ns['nv'];E=ns['ne'];B=ns['B1'];faces=ns['nf2']
assert N==27360 and E==85050
edges=ns['edges']; deg=np.asarray(abs(B).sum(axis=1)).ravel().astype(int)
adj=[[] for _ in range(N)]
for a,b in edges:adj[a].append(b);adj[b].append(a)
low=set(np.flatnonzero(deg==4).tolist());frame=set(range(ns['cell']))
def components(V):
 todo=set(V);out=[]
 while todo:
  u=todo.pop();q=deque([u]);comp=[u]
  while q:
   u=q.popleft()
   for v in adj[u]:
    if v in todo:todo.remove(v);q.append(v);comp.append(v)
  out.append(comp)
 return out
cs=components(low);assert len(cs)==1575 and {len(c) for c in cs}=={15}
# Each low component is subdivision of K3,3: six triangle centers,
# nine flags representing edges between them.
for c in cs:
 C=set(c);ts={v for v in c if v>=ns['tri']};fs=C-ts
 assert len(ts)==6 and len(fs)==9
 tt={v:set() for v in ts}
 for f in fs:
  v,w=[v for v in adj[f] if v in ts];tt[v].add(w);tt[w].add(v)
 a=next(iter(ts));b=tt[a];aa=ts-b
 assert len(aa)==len(b)==3 and all(tt[v]==(b if v in aa else aa) for v in ts)
assert len(components(low|frame))==1
# Moving positive charge with negative fixed at a triangle center.
neg=ns['tri'];assert neg in low
start=next(u for u in adj[neg] if u in low)
def energy(u):
 return int(deg[u]+deg[neg]+2*(neg in adj[u]))
def reachable(threshold):
 V={u for u in low|frame if u!=neg and energy(u)<=threshold}
 if start not in V:return set()
 Q=deque([start]);seen={start}
 while Q:
  for v in adj[Q.popleft()]:
   if v in V and v not in seen:seen.add(v);Q.append(v)
 return seen
r17=reachable(17);r18=reachable(18)
assert len(r17)==14 and len(r18)==len(low|frame)-1
# Spanning-tree constructive divergence for arbitrary mod-N charges with sum zero.
parent=[-1]*N;parent[0]=0;order=[0]
for u in order:
 for v in adj[u]:
  if parent[v]<0:parent[v]=u;order.append(v)
assert len(order)==N
rng=np.random.default_rng(123)
checks=0
for n in [np.ones(N,dtype=np.int64),rng.integers(-200,201,N,dtype=np.int64),np.zeros(N,dtype=np.int64)]:
 if not (int(n.sum())%N==0): n[0]-=int(n.sum())%N
 z=n.copy()%N;flow=np.zeros(N,dtype=np.int64)
 for v in reversed(order[1:]):
  flow[v]=z[v];z[parent[v]]=(z[parent[v]]+z[v])%N
 assert z[0]==0
 recovered=flow.copy()
 for v in order[1:]:recovered[parent[v]]-=flow[v]
 assert np.all((recovered-n)%N==0);checks+=N
# Tiny actual quotient check with Z6 along triangle, face gauge shifts connect all flows.
q=6;tiny={}
for f in itertools.product(range(q),repeat=3):
 b=((f[2]-f[0])%q,(f[0]-f[1])%q,(f[1]-f[2])%q)
 tiny.setdefault(b,[]).append(f)
assert len(tiny)==q*q and all(len(v)==q for v in tiny.values())
for v in tiny.values():assert set(v)=={tuple((a+t)%q for a in v[0]) for t in range(q)}
# integer neutrality bound and locality obstruction
result={'vertices':N,'edges':E,'faces':faces,'cycle_flow_registers':E-N+1,'face_gauge_relation_rank':E-N+1,'face_redundancy_count':faces-(E-N+1),'low_components':len(cs),'component_type':'subdivision K3,3','n_low':len(low),'min_zero_sum_pair_energy':8,'adjacent_pair_min_energy':10,'fixed_negative_triangle_positive_reachable_at_17':len(r17),'reachable_at_18':len(r18),'cross_cell_pair_barrier':18,'min_unit_increment_events_to_change_mean_branch':N,'tree_flow_congruences_verified':checks,'tiny_Z6_charge_configurations':len(tiny),'tiny_flows_per_config':q,'scope':'integer gradient cost only; kappa/beta and quantum matrix elements can change physical excitation barrier'}
print(json.dumps(result,indent=2))
