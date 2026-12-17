"""Encoded parity factory. Search an optimal single-burst detecting schedule."""
from pathlib import Path
from itertools import combinations
import json
import numpy as np

def search(limit):
    def rec(path,m,seen,cost):
        if len(path)==16:
            if cost+path[-1].bit_count()<=limit:
                yield path[1:]
            return
        for u in sorted(set(range(1,16))-set(path),key=lambda u:((path[-1]^u).bit_count(),u)):
            new=cost+(path[-1]^u).bit_count()
            if new+16-len(path)>limit:continue
            if m^u in seen and len(path)<15:continue
            yield from rec(path+[u],m^u,seen|{m^u},new)
    return next(rec([0],0,{0},0),None)
def channel(path,p,gate,read,burst):
    # low four bits = check flips, high bit = output phase error
    I=np.arange(32)
    dist=np.eye(32)[0]
    def mix(d,q,errors):
        return (1-q)*d+q*sum(d[I^e] for e in errors)/len(errors)
    last=0
    for u in path+[0]:
        for j in range(4):
            e=1<<j
            if (u^last)&e:
                last^=e
                dist=mix(dist,gate,[e,16^last,16^last^e])
        if u:
            dist=mix(dist,p,[16^u])
    for j in range(4):
        dist=mix(dist,read,[1<<j])
    faults=[]
    for i in range(15):
        f=0
        for j in range(i,min(i+14,15)):
            f^=16^path[j]
            faults.append(f)
    dist=mix(dist,burst,faults)
    assert abs(dist.sum()-1)<1e-10
    return dict(accept=float(dist[0]+dist[16]),conditional=float(dist[16]/(dist[0]+dist[16])),
        bursts=len(faults),silent=faults.count(16),invisible=faults.count(0))
def run():
    assert search(16) is None and search(18) is None
    order=search(20)
    assert sorted(order)==list(range(1,16))
    controls=[]
    walk=[0]+order+[0]
    for a,b in zip(walk,walk[1:]):
        controls.append([j for j in range(4) if (a^b)>>j&1])
    assert sum(map(len,controls))==20
    for x in range(16):
        for y in (0,1):
            assert (-sum(y^((x&u).bit_count()%2) for u in order))%8==y
    # f linear over two bits, so same computation applies to any parity.
    gray=[i^(i>>1) for i in range(1,16)]
    results={}
    for tag,path in [('optimal',order),('gray',gray)]:
        results[tag]=[channel(path,.01,g,g,b) for g,b in [(0,0),(0,.01),(.0001,.01),(.001,.01)]]
    assert results['optimal'][0]['conditional']<3.61e-5
    assert not results['optimal'][0]['silent']+results['optimal'][0]['invisible']
    # Single correlated source can contaminate every slot.
    assert np.bitwise_xor.reduce(order)==0
    return dict(order=order,toggles=controls,results=results)
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
