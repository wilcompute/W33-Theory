"""Enumerate invariant extended Golay codes on the 24 ray relations, without a supplied code."""
from itertools import combinations
from collections import Counter
import json

def reduce_basis(seq):
    d={}
    for x in seq:
        for i in sorted(d,reverse=True):
            if (x>>i)&1:x^=d[i]
        if not x:continue
        if any((x&y).bit_count()%2 for y in d.values()):return None
        j=x.bit_length()-1
        for i,y in d.items():
            if y>>j&1:d[i]^=x
        d[j]=x
    return tuple(d[i] for i in sorted(d))

def weights(B):
    a=[0]
    for x in B:a+=[x^y for y in a]
    return Counter(x.bit_count() for x in a)

def run():
    with open('ray_coordinates.json') as f:obj=f.read()
    objects=[tuple(map(tuple,x)) for x in json.loads(obj)['coordinates']]
    with open('octa_action.json') as f:G=[tuple(i-1 for i in g) for g in json.load(f)['generators']]
    def act(g,v):return tuple(sorted(tuple(sorted(g[i] for i in b)) for b in v))
    perms=[[objects.index(act(g,v)) for v in objects] for g in G]
    table=[[[sum(1<<p[8*j+i] for i in range(8) if m>>i&1) for m in range(256)] for j in range(3)] for p in perms]
    seen=set();seeds=set();sizes=Counter()
    for v in combinations(range(24),8):
        m=sum(1<<i for i in v)
        if m in seen:continue
        Q=[m];seen.add(m)
        for a in Q:
            for l,c,r in table:
                z=l[a&255]|c[(a>>8)&255]|r[a>>16]
                if z not in seen:seen.add(z);Q.append(z)
        B=reduce_basis(Q+[(1<<24)-1])
        if B and 4 not in weights(B):seeds.add(B)
        sizes[len(Q)]+=1
    assert len(seen)==735471
    todo=sorted(seeds);done=set(todo);answers=[]
    for B in todo:
        if len(B)==12:
            assert weights(B)=={0:1,8:759,12:2576,16:759,24:1}
            answers.append(B);continue
        for C in seeds:
            E=reduce_basis(B+C)
            if E and E not in done:
                done.add(E)
                if 4 not in weights(E):todo.append(E)
    assert answers
    def words(B):
        a=[0]
        for x in B:a+=[x^y for y in a]
        return set(a)
    common=set.intersection(*(words(B) for B in answers))
    octads=sorted(x for x in common if x.bit_count()==8)
    assert len(octads)==3 and sum(octads)==(1<<24)-1 and (octads[0]|octads[1]|octads[2])==(1<<24)-1
    anchors=[]
    for x in octads:
        cells=set()
        for i,obj in enumerate(objects):
            if x>>i&1:
                cells.add(tuple(sorted(v for v,n in Counter(a for b in obj for a in b).items() if n==4)))
        anchors.append(sorted(cells))
    return dict(common_anchors=anchors,orbit_count=sum(sizes.values()),seeds=len(seeds),states=len(todo),solutions=len(answers),common_weights=dict(Counter(x.bit_count() for x in common)),bases=sorted(answers))
if __name__=='__main__':print(json.dumps(run(),indent=2))