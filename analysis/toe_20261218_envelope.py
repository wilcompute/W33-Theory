"""Automorphisms preserving the full 128-code set via rare octad incidences."""
from toe_20261218_golay_bridge import *
import igraph as ig
from sympy.combinatorics import Permutation,PermutationGroup
freq=Counter()
for m0,b0 in codes:
    t=span(m0)
    freq.update(tuple(np.flatnonzero(v)) for v in t[t.sum(1)==8])
Q={m.tobytes():i for i,(m,b) in enumerate(codes)}
for limit in [128,48,32,20,12,4]:
    edges=[k for k,v in freq.items() if v>=limit]
    F=ig.Graph(n=len(edges)+24,edges=[(i+24,int(v)) for i,t in enumerate(edges) for v in t])
    colors=[0]*24+[freq[k] for k in edges]
    order=F.count_automorphisms(color=colors)
    print(limit,order,flush=True)
    perms=[p[:24] for p in F.automorphism_group(color=colors)]
    action=[[Q.get(basis(m[:,p]).tobytes(),-1) for m,b in codes] for p in perms]
    if all(-1 not in t for t in action):break
assert all(-1 not in t for t in action)
S=PermutationGroup([Permutation(p) for p in action])
print(order,S.order(),list(map(len,S.orbits())))
out=dict(threshold=limit,order=order,effective=S.order(),orbit_sizes=sorted(map(len,S.orbits())),generators=perms)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
