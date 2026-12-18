"""Transport marked tomotope code through every paired Golay isomorphism, using BLISS."""
import json
from pathlib import Path
from collections import Counter,defaultdict
from toe_20261218_golay_bridge import codes,span,basis,np,kernel
p=Path(__file__)
def mat(x):return (np.array(x)[:,None]>>np.arange(24))&1
def key(m):return tuple(map(int,basis(m)@(1<<np.arange(24))))
t=json.loads(p.with_name('toe_20261218_tomo_transport.json').read_text())
hits=defaultdict(list)
for i,a in enumerate(t['maps']):
    for x in t['orbit']:
        hits[key(mat(x)[:,np.argsort(a)])].append(i)
heavy=sorted(x for x,h in hits.items() if len(h)==32)
M=np.array([[int(i in hits[x]) for i in range(128)] for x in heavy])
split=json.loads(p.with_name('toe_20261218_landscape.json').read_text())['split']
perms=json.loads(p.with_name('toe_20261218_orbits.json').read_text())['stabilizer']
def action(L):
    L=list(L)
    from sympy.combinatorics import PermutationGroup,Permutation
    P=PermutationGroup([Permutation([L.index(key(mat(x)[:,a])) for x in L]) for a in perms])
    return [P.order(),sorted(map(len,P.orbits())),sorted(map(len,P.stabilizer(0).orbits()))]
print(len(heavy),action(heavy),Counter(M.sum(0)),Counter(M[:,split].sum(0)),Counter((M@M.T).ravel()))
out={}
for n in sorted(set(map(len,hits.values()))):
    L=sorted(x for x,h in hits.items() if len(h)==n)
    out[n]=action(L)
    print(n,out[n][:2])
from itertools import combinations
N=np.unique(M,axis=0)
assert N.shape==(6,128) and sorted(Counter(map(tuple,M)).values())==[4]*6
assert all(sorted(row)==[0,8,8,8,8,32] for row in N@N.T)
def distance(b):
    return 2 if len(set(map(tuple,b.T)))<24 else 4
edges=[tuple(map(int,np.flatnonzero(x))) for x in N.T]
status=Counter((len(e),distance(b),i in split) for i,(e,(m,b)) in enumerate(zip(edges,codes)))
print(status)
def act(a):
    idx={key(m):i for i,(m,b) in enumerate(codes)}
    pt=[idx[key(m[:,a])] for m,b in codes]
    return [list(map(tuple,N)).index(tuple(x[pt])) for x in N]
from sympy.combinatorics import PermutationGroup,Permutation
F=PermutationGroup([Permutation(act(a)) for a in perms])
print(F.order(),F.orbits())
assert Counter(map(len,edges))=={0:32,2:96}
def equal_pairs(b):
    return tuple((i,j) for i,j in combinations(range(24),2) if np.array_equal(b[:,i],b[:,j]))
faults=[equal_pairs(b) for m,b in codes]
print(Counter(faults).most_common(4),len(set(faults)),len(set(sum(faults,()))))
print('maps',Counter(len({f for f,t in zip(faults,edges) if t==e}) for e in set(edges)),Counter(len({e for e,t in zip(edges,faults) if t==f}) for f in set(faults)))
print('sample',list(zip(faults,edges))[:6])
import igraph as ig
E=sorted(set(edges)-{()});D=sorted(set(faults)-{()})
Z=sorted(set(sum(faults,())))
joint=Counter((D.index(f),E.index(e)) for f,e in zip(faults,edges) if e)
J=ig.Graph(24,[(i,j+12) for i,j in joint])
faultGraph=ig.Graph(12,[(Z.index(a),Z.index(b)) for a,b in D])
print('cycles',J.connected_components().sizes(),faultGraph.connected_components().sizes(),Counter(joint.values()))
print('shared',Counter(len(set(E[i])&set(E[j])) for i,j in [tuple(x-12 for x in J.neighbors(k)) for k in range(12)]))
assert all(bool(e)==(distance(b)==2) for e,(m,b) in zip(edges,codes))
assert all(len(set(map(tuple,m.T)))==24 for m,b in codes)
opp={i:next(j for j in range(6) if not N[i]@N[j]) for i in range(6)}
assert all(tuple(sorted(map(opp.get,e))) in {u for u,v in zip(edges,faults) if v==f} for e,f in zip(edges,faults))
assert sorted(J.connected_components().sizes())==[4]*6 and set(joint.values())=={4}
assert sorted(faultGraph.connected_components().sizes())==[4]*3
assert sorted(map(len,F.orbits()))==[3,3] and F.order()==6
assert all(len({tuple(x) for x in m.T})==24 for m,b in codes)
def bitsets():
    for component in faultGraph.connected_components():
        yield sorted(i for j in component for i in Z[j])
octads=sorted(bitsets())
print('defect components',octads)
stats={str(k):v for k,v in status.items()}
p.with_suffix('.json').write_text(json.dumps(dict(antipodes=opp,octads=octads,joint=J.connected_components().sizes(),defect_graph=faultGraph.connected_components().sizes(),actions=out,heavy=heavy,incidence=[hits[x] for x in heavy],stats=stats,edges=edges,faults=faults,image=int(F.order()),generators=[act(a) for a in perms]),separators=(',',':'))+'\n')
