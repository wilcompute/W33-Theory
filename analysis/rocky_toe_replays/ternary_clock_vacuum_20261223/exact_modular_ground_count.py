"""Exact ground-basis cardinalities from strict order polynomials and ternary clock covers."""
from selector_functions import *
from itertools import combinations
from functools import lru_cache
Q=21;FULL=(1<<21)-1
def count(L,v):
 pred=[0]*21
 for star in star_orders(L,v):
  for a,b in zip(star,star[1:]):pred[b]|=1<<a
 @lru_cache(None)
 def transitions(mask):
  free=[i for i,m in enumerate(pred) if not ((mask>>i)&1) and (m&~mask)==0]
  assert len(free)<=3
  out=[mask]
  for k in range(1,len(free)+1):
   out.extend(mask|sum(1<<i for i in z) for z in combinations(free,k))
  return out
 dp={0:1}
 for _ in range(Q):
  go=Counter()
  for mask,n in dp.items():
   for z in transitions(mask):go[z]+=n
  dp=go
 return dp.get(FULL,0)
rows=[]
for m,mult in [(7,42),(11,28)]:
 L,G,live=states(m);nc,labs=connected_components(G[live][:,live],directed=True,connection='strong');sizes=Counter(labs.tolist());counts=Counter()
 for z,c in zip(live,labs):counts[int(c)]+=count(L,p[z])
 total=sum(counts.values());ground=sum(3*sizes[c]*counts[c] for c in counts)
 rows.append({'mask':m,'mask_count':mult,'ordinary_rank_assignments_per_mask':total,'modular_certificate_basis_states_per_mask':ground,'SCC':[{'size':sizes[c],'static_residue_assignments':counts[c],'certificate_states':3*sizes[c]*counts[c]} for c in sorted(counts)]})
assert rows[0]['ordinary_rank_assignments_per_mask']==7540961316
assert rows[1]['ordinary_rank_assignments_per_mask']==1754055954
total=sum(r['mask_count']*r['modular_certificate_basis_states_per_mask'] for r in rows)
print(json.dumps({'Q':Q,'M':3*Q,'rows':rows,'total_ground_basis_states':total,'uniform_unique_ground_missing_probability':rows[0]['mask_count']*rows[0]['modular_certificate_basis_states_per_mask']/total},indent=2))
