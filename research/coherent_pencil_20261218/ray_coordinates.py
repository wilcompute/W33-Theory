"""Geometric realization of the 24 Golay coordinates as correlations of wall rays."""
from tomo_transport import mul
import itertools,json

def run():
    with open('golay_wall.json') as stream:f=json.load(stream)
    A=list(map(tuple,f['wall_generators']));B=list(map(tuple,f['golay_generators']))
    D={tuple(range(12)):tuple(range(24))};Q=list(D)
    for p in Q:
        for a,b in zip(A,B):
            z=mul(p,a)
            if z not in D:D[z]=mul(D[p],b);Q.append(z)
    H=[p for p,g in D.items() if not g[0]]
    def act(p,v):return tuple(sorted(tuple(sorted(p[i] for i in block)) for block in v))
    seed=(0,2,6)
    v=tuple(sorted(set(tuple(sorted(h[i] for i in seed)) for h in H)))
    objects={g[0]:act(p,v) for p,g in D.items()}
    assert len(set(objects.values()))==24
    assert all(act(p,objects[i])==objects[g[i]] for i in range(24) for p,g in D.items())
    from collections import Counter
    degrees=[Counter(j for b in obj for j in b) for obj in objects.values()]
    anchors=[tuple(sorted(j for j,d in c.items() if d==4)) for c in degrees]
    assert set(Counter(anchors).values())=={2} and len(set(anchors))==12
    with open('octa.json') as stream:masks=next(r for r in json.load(stream) if r['order']==192)['supports']
    code=[]
    for m in range(4096):
        x=0
        for j in range(12):
            if m>>j&1:x^=0xae3<<j
        code.append(x|((x.bit_count()%2)<<23))
    words=set(code)
    assert set(masks)<=words
    basis=[code[1<<j] for j in range(12)]
    assert all(sum(1<<g[j] for j in range(24) if m>>j&1) in words for g in D.values() for m in basis)
    return dict(relation=v,coordinates=[objects[j] for j in range(24)],checks=24*len(D),anchors=sorted(set(anchors)),weights=dict(Counter(m.bit_count() for m in code)))
if __name__=='__main__':print(json.dumps(run(),indent=2))