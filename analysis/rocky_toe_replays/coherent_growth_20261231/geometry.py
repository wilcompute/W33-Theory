"""Construct the two-syndrome Pauli geometry and classify its flag readouts."""
from itertools import product,combinations
from collections import Counter
import numpy as np
from global_channel import LABEL

addresses = list(product(range(3),repeat=2))
vectors = list(product(range(3),repeat=4))
def point(x):
    return min(tuple(x),tuple((-i)%3 for i in x))

def bracket(a,b):
    return sum(a[i]*b[i+2]-b[i]*a[i+2] for i in range(2))%3

def test():
    p = sorted(set(map(point,vectors[1:])))
    lines = set()
    for a,b in combinations(p,2):
        if not bracket(a,b):
            lines.add(frozenset([a,b,point((np.array(a)+b)%3),point((np.array(a)-b)%3)]))
    assert len(lines)==len(p)==40
    assert all(sum(a in L for L in lines)==4 for a in p)
    assert all(sum(bracket(a,b)==0 for b in L)==1 for a in p for L in lines if a not in L)
    # In each joint eigenbasis support is an orbit of translations.
    partitions = []
    for L in lines:
        H = {(0,0)}
        for v in L:
            H |= {v[:2],tuple(-a%3 for a in v[:2])}
        partitions.append({frozenset(((x+u)%3,(y+v)%3) for u,v in H) for x,y in addresses})
    assert Counter(map(len,partitions))=={1:27,3:12,9:1}
    def flags(S):
        neg = {(-x%3,-y%3) for x,y in S}
        return sum(any(not C&neg and C&S for C in P) for P in partitions)
    out = {}
    for l in (6,7):
        hist = Counter(flags(set(a)|{(0,0)}) for a in combinations(addresses[1:],l-1))
        out[l] = dict(census=dict(hist),original=flags(set(LABEL[:l])))
    assert out[7]['census']=={0:4,1:24}
    assert out[6]['census']=={1:48,4:8}
    # Inversion sends displacement v to -v, fixing the full projective geometry.
    assert all(point(tuple(-i%3 for i in v))==point(v) for v in p)
    return out
if __name__=='__main__':
    print(test())
