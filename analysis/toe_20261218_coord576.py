"""Analyze the full 576 coordinate action and pull the lifted S3's back to octads."""
from pathlib import Path
from mmgroup import mat24
from sympy.combinatorics import Permutation,PermutationGroup
from collections import Counter
import json
p=Path(__file__)
def read(s):return json.loads(p.with_name('toe_20261218_'+s+'.json').read_text())
r=next(x for x in read('logical_six') if x['index']==4)
G=PermutationGroup([Permutation(a) for a in r['permutations']])
group=list(G.generate_schreier_sims())
def stats(g):return [int(g.order()),int(g.center().order()),int(g.derived_subgroup().order()),sorted(map(len,g.orbits())),Counter(int(a.order()) for a in g.generate_schreier_sims())]
C3=[a for a in group if a.order()==3]
print(stats(G),stats(G.stabilizer(0)))
norms={}
for x in C3:
    N=G.normal_closure([x])
    norms.setdefault(tuple(sorted(tuple(a.array_form) for a in N.generate_schreier_sims())),N)
print([stats(x)[:4] for x in norms.values()])
from itertools import permutations,product
def partition(N):
    return sorted([sorted(s) for s in N.orbits()])
F=sorted([partition(n) for n in norms.values() if n.order()==12],key=len)
assert list(map(len,F))==[4,6]
addr=[tuple(next(i for i,b in enumerate(B) if j in b) for B in F) for j in range(24)]
assert len(set(addr))==24
def act(x,B):return tuple(B.index(sorted(x(i) for i in b)) for b in B)
pairs={(act(x,F[0]),act(x,F[1])) for x in group}
Q=PermutationGroup([Permutation(list(b)) for a,b in pairs])
print('product',len(pairs),stats(Q))
assert len(pairs)==576 and Q.order()==48
# Identify the six points with two-subsets by enumerating labelings.
from itertools import combinations
E=list(combinations(range(4),2))
edges={tuple(E.index(tuple(sorted([p[i],p[j]]))) for i,j in E) for p in permutations(range(4))}
six={b for a,b in pairs if a==tuple(range(4))}
z=next(p for p in Q.center().generate_schreier_sims() if not p.is_identity)
clean={(a,tuple(z(i) for i in b) if Permutation(list(a)).signature()==-1 else b) for a,b in pairs}
assert clean==set(product(permutations(range(4)),six))
print('untwisted',len(six))
labels=[a for a in permutations(range(6)) if {tuple(a[b[a.index(i)]] for i in range(6)) for b in six}==edges]
print('edge maps',len(labels))
# Row and column relabeling on Latin squares.
rows=list(permutations(range(4)))
latin=[s for s in product(rows,repeat=4) if all(len(set(t))==4 for t in zip(*s))]
def image(x,p,q):return tuple(tuple(x[i][j] for j in q) for i in p)
left=set(latin);sizes=[]
while left:
    x=next(iter(left));orb={image(x,p,q) for p,q in product(rows,repeat=2)}
    left-=orb;sizes.append(len(orb))
print('latin',Counter(sizes))
O=read('tomo')['octads']
records=[]
for batch in read('octad_s3'):
    for row in batch:
        phi=next(x['phi'] for x in read('mathieu') if x['index']==row['index'])
        perms=[]
        for n in row['section']:
            a=mat24.m24num_to_perm(int(n))
            b=Permutation([phi.index(a[phi[j]]) for j in range(24)])
            if b.order()==2:
                o,=[o for o in O if sorted(b(i) for i in o)==o]
                perms.append(sum(i==b(i) for i in o))
        records.append(dict(index=row['index'],fixed=perms))
print(records)
p.with_suffix('.json').write_text(json.dumps(dict(address=addr,edge_map=labels[:1],latin=sorted(sizes),group=stats(G),stabilizer=stats(G.stabilizer(0)),normal=[stats(x) for x in norms.values()],involutions=records),indent=1)+'\n')
