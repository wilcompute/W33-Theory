"""Native configuration -> Kummer orbifold via difference Abel-Jacobi map.
Integral surjectivity certificate on relative translation lattice; no canonical spectral marking."""
import itertools as it,json,numpy as np
from collections import deque
from toe_20261215_depth_and_exchange import graph
def main():
 E,M,adj,L=graph()
 root=next(v for v,a in enumerate(adj) if len(a)==3);arms=[b for b,i in adj[root]]
 # Choose spanning tree containing the actual exchange star.
 par={root:None,**{a:root for a in arms}};Q=[root,*arms]
 for a in Q:
  for b,i in adj[a]:
   if b not in par:par[b]=a;Q.append(b)
 assert len(Q)==80
 tree={tuple(sorted((a,b))) for a,b in par.items() if b is not None}
 edges=[e for i,e in enumerate(E) if i not in M and e not in tree];D=len(edges);assert D==78
 ix={e:i for i,e in enumerate(edges)}
 def step(a,b):
  q=np.zeros(D,dtype=int);e=tuple(sorted((a,b)))
  if e in ix:q[ix[e]]=1 if a<b else -1
  return q
 def path(a,b):
  ap=[a];bp=[b]
  while par[ap[-1]] is not None:ap.append(par[ap[-1]])
  while par[bp[-1]] is not None:bp.append(par[bp[-1]])
  k=next(q for q in ap if q in bp)
  return ap[:ap.index(k)+1]+bp[:bp.index(k)][::-1]
 def flux(p):return sum((step(a,b) for a,b in zip(p,p[1:])),np.zeros(D,dtype=int))
 # Ordered config connectivity gives conjugating paths for loops based at different configurations.
 base=(arms[0],arms[1]);prev={base:None};Q=[base]
 for a,b in Q:
  for c,i in adj[a]:
   if c!=b and (c,b) not in prev:prev[c,b]=(a,b);Q.append((c,b))
  for c,i in adj[b]:
   if c!=a and (a,c) not in prev:prev[a,c]=(a,b);Q.append((a,c))
 assert len(Q)==80*79
 def access(t):
  q=[t]
  while q[-1]!=base:q.append(prev[q[-1]])
  return q[::-1]
 def track(p):
  d=np.zeros(D,dtype=int);s=d.copy()
  for (a,b),(c,e) in zip(p,p[1:]):
   if a!=c:assert b==e;d+=step(a,c);s+=step(a,c)
   else:assert b!=e;d-=step(b,e);s+=step(b,e)
  return d,s
 witness=[]
 for j,(a,b) in enumerate(edges):
  cyc=[a]+path(b,a)
  assert len(set(cyc[:-1]))==len(cyc)-1
  spectator=next(q for q in range(80) if q not in cyc)
  ac=access((a,spectator));loop=ac+[(c,spectator) for c in cyc[1:]]+ac[-2::-1]
  d,s=track(loop);assert np.array_equal(d,np.eye(D,dtype=int)[j]) and np.array_equal(s,d)
  witness.append({'non_tree_edge':[a,b],'tree_cycle':cyc,'spectator':spectator,'access_length':len(ac)-1})
 a,b,c=arms
 exch=[(a,b),(root,b),(c,b),(c,root),(c,a),(root,a),(b,a)]
 d,s=track(exch);assert not np.any(d) and not np.any(s)
 # Each square from disjoint traversals commutes in the ordered cover;
 # Abel-Jacobi difference changes sign on swap. Verify actual full square count.
 sq=0
 for (a,b),(c,d) in it.combinations([e for i,e in enumerate(E) if i not in M],2):
  if len({a,b,c,d})!=4:continue
  d0,s0=track([(a,c),(b,c),(b,d),(a,d),(a,c)])
  assert not np.any(d0) and not np.any(s0);sq+=1
 assert sq==11784
 # choose first 14 coordinates, arbitrary symplectic marking of spectral lattice.
 # Mod2 difference=total. On a nonzero T character extend by reflection sign -;
 # corrected by T(total) obtains exact exchange parity even for translations.
 # On witnesses and every edge identity verified; any loop follows by composition.
 return {'spatial_cycle_rank':D,'ordered_configuration_states':len(Q),'squares':sq,'translation_witness_rank':D,'surjective_difference_group':'Z^78 semidirect Z2 (inversion)','exchange_loop':exch,'exchange_difference_zero':True,'fundamental_cycles':witness,'chosen_spectral_lattice_rank':14,'lattice_projection':'first 14 fundamental coordinates, arbitrary marking, surjective','spectral_character_correction':'chi_T(difference,parity)=(-1)^parity * T(total_flux mod2); equality because difference and total agree mod2. No exact equality to exchange alone for surjective nonzero T on translation lattice; correct by spatial T or restrict translations to index-two kernel.','scope':'actual equivariant difference Abel-Jacobi map on configuration complex into marked Kummer orbifold; lattice quotient choice not canonical or physical identification'}
if __name__=='__main__':print(json.dumps(main(),indent=2))
