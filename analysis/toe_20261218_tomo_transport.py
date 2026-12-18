"""Transport marked tomotope code through every paired Golay isomorphism, using BLISS."""
import igraph as ig,json
from pathlib import Path
from collections import Counter,defaultdict
from toe_20261218_golay_bridge import codes,span,basis,np,kernel
p=Path(__file__)
d=p.parent/'2026-12-10_toe_tomotope_golay_embedding_audit'
B=json.loads((d/'results.json').read_text())['column']['targetBasis']
G=json.loads((d/'verify.js').read_text().split(',G=')[1].split(';')[0])
u=json.loads(p.with_name('toe_20261218_tomo_fixed.json').read_text())['column']['(32, True)'][1]
def mat(x):return (np.array(x)[:,None]>>np.arange(24))&1
def structure(m,z):
    w=span(m)
    g=ig.Graph(783,[(i,j+24) for j,x in enumerate(w[w.sum(1)==8]) for i in np.flatnonzero(x)]+[(i,v) for i,v in enumerate(z) if i<v])
    return g
g=structure(basis(mat(G)),u)
print(g.count_automorphisms())
gens=[a[:24] for a in g.automorphism_group()]
def key(m):return tuple(map(int,basis(m)@(1<<np.arange(24))))
Q=[key(mat(B))];seen=set(Q)
for x in Q:
    for a in gens:
        y=key(mat(x)[:,a])
        if y not in seen:seen.add(y);Q.append(y)
print(len(Q))
c=kernel(basis(np.vstack([m for m,b in codes])))
z=[next(j for j in range(24) if j!=i and np.array_equal(c[:,i],c[:,j])) for i in range(24)]
hits=defaultdict(list);checks=Counter();maps=[]
for i,(m,b) in enumerate(codes):
    ok,a,r=g.isomorphic_bliss(structure(m,z),return_mapping_12=True,return_mapping_21=True)
    assert ok and key(mat(G)[:,r[:24]])==key(m)
    maps.append(a[:24])
    for x in Q:
        s=mat(x)[:,r[:24]]
        assert len(basis(np.vstack([s,c])))==7 and len(basis(np.vstack([s,m])))==12
        hits[key(s)].append(i)
        checks[16-len(basis(np.vstack([s,b])))]+=1
hist=Counter(map(len,hits.values()))
print(hist,checks)
p.with_suffix('.json').write_text(json.dumps(dict(maps=maps,orbit=Q,multiplicity=hist,check_intersection=checks,largest=max(hits.values(),key=len)),separators=(',',':'))+'\n')
