"""Incidence of other Golay octads with the eight-element kernel."""
from mmgroup import mat24
from collections import Counter
from itertools import product
import json
p=json.load(open('sections.json'))['mapping']
S=json.load(open('octa.json'))[1]['supports']
K=json.load(open('kernels.json'))['39_support']['kernel']
W=[mat24.vect_to_gcode(sum(1<<p[i] for i in range(24) if s>>i&1)) for s in S]
def label(w):return sum(int(mat24.scalar_prod(w,k))<<i for i,k in enumerate(K))
V=[mat24.octad_to_gcode(j) for j in range(759)]
mu=Counter(label(v) for v in V)
O=[mat24.gcode_to_vect(v) for v in W]
def paired(s):
    return all((s&u&v) in (0,u&v) for u in O for v in O if u!=v)
L=[v for v in V if paired(mat24.gcode_to_vect(v))]
assert len(L)==39
allcode=[v for v in range(4096) if paired(mat24.gcode_to_vect(v))]
energies=Counter(label(v) for v in allcode)
B=[]
for a,b,c in product(range(2),repeat=3):
    B.append(int(mat24.cocode_weight(a*K[0]^b*K[1]^c*K[2])))
out=dict(octads=dict(mu),paired=dict(Counter(label(v) for v in L)),paired_code=dict(energies),weights=B)
from itertools import combinations
neutral=[v for v in range(4096) if label(v)==0]
cosets=[]
remaining=set(neutral)
while remaining:
    t=min(remaining);block={t^x for x in allcode}
    remaining-=block
    cosets.append(block)
assert len(cosets)==4
out['cosets']=[dict(Counter(int(mat24.gcode_to_vect(x)).bit_count() for x in C)) for C in cosets]
def parity(x,y):return (x&y).bit_count()%2
checks=[int(mat24.gcode_to_vect(v)) for v in allcode]
reps=[int(mat24.gcode_to_vect(min(c))) for c in cosets[1:]]
def logical(x):return tuple(parity(x,y) for y in reps)
Z=Counter()
for w in [1,2]:
    for I in combinations(range(24),w):
        x=sum(1<<i for i in I)
        if all(not parity(x,c) for c in checks):
            Z[str((w,logical(x)))]+=1
out['Z']=dict(Z)
gs=[mat24.m24num_to_perm(i) for i,c in json.load(open('kernels.json'))['39_support']['generators']]
perms=[]
for g in gs:
    m={v:int(mat24.vect_to_gcode(sum(1<<g[i] for i in range(24) if mat24.gcode_to_vect(v)>>i&1))) for v in V}
    perms.append(m)
def orbits(U):
    q=set(U);sizes=[]
    while q:
        seen={min(q)};L=list(seen)
        for x in L:
            for m in perms:
                if m[x] not in seen:seen.add(m[x]);L.append(m[x])
        assert seen<=q
        q-=seen;sizes.append(len(seen))
    return sorted(sizes)
out['orbits']=[orbits(A) for A in [L,[v for v in V if v not in L and not label(v)],[v for v in V if label(v)]]]
def closure(G):
    A=[tuple(range(len(G[0])))]
    for x in A:
        for y in G:
            z=tuple(y[i] for i in x)
            if z not in A:A.append(z)
    return len(A)
out['logical_order']=closure([tuple(next(i for i,C in enumerate(cosets) if g[next(x for x in V if x in c)] in C) for c in cosets) for g in perms])
axes=[]
for i,j in combinations(range(6),2):
    if i//2==j//2:continue
    axes.append((3-i//2-j//2,logical(O[i]&O[j])))
out['axis_labels']={i:sorted(set(y for x,y in axes if i==x)) for i in range(3)}
print(out['axis_labels'])
json.dump(out,open('syndrome.json','w'),indent=2)
