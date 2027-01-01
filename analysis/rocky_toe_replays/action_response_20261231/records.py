"""Loss channels on the two-row singlet branch. No dense carrier tensors."""
from collections import defaultdict
from itertools import permutations, product
from math import factorial, comb, prod, sqrt
import numpy as np


def minors(n):
    p = {(0,)*6: 1}
    for i, count in enumerate(n):
        for _ in range(count):
            q = defaultdict(int)
            for o, a in p.items():
                for b in (0, 1):
                    u = list(o)
                    u[2*((i+1)%3)+b] += 1
                    u[2*((i+2)%3)+1-b] += 1
                    q[tuple(u)] += (-1)**b*a
            p = {k:v for k,v in q.items() if v}
    d = {o:a*sqrt(prod(map(factorial,o))) for o,a in p.items()}
    norm = sqrt(sum(a*a for a in d.values()))
    return {o:a/norm for o,a in d.items()}


def code(s, power):
    weights = {(0,0,0):1}
    for _ in range(power):
        w = defaultdict(int)
        for n,a in weights.items():
            for v in permutations((0,s,2*s)):
                sign = 1 if (v[1]-v[0])% (3*s)==s else -1
                w[tuple(x+y for x,y in zip(n,v))] += sign*a
        weights = {k:v for k,v in w.items() if v}
    den = sum(x for x in weights.values() if x>0)
    assert sum(weights.values()) == 0
    states = [{},{}]
    for n,a in weights.items():
        states[int(a<0)].update({o:sqrt(abs(a)/den)*b for o,b in minors(n).items()})
    for state in states:
        assert abs(sum(a*a for a in state.values())-1)<1e-12
        # Collective spin raising kills a weight zero state iff singlet.
        raised = defaultdict(float)
        for o,a in state.items():
            assert sum(o[::2]) == sum(o[1::2])
            for j in range(0,6,2):
                if o[j+1]:
                    u = list(o)
                    u[j] += 1
                    u[j+1] -= 1
                    raised[tuple(u)] += a*sqrt(u[j]*o[j+1])
        assert max(map(abs,raised.values()))<1e-12
    return states


def splits(t, d=6):
    if d==1:
        yield (t,)
    else:
        for i in range(t+1):
            for rest in splits(t-i,d-1):
                yield (i,)+rest


def leak(states, family=None, t=0):
    lost = list(splits(t))
    env = defaultdict(list)
    for bit,state in enumerate(states):
        for o,a in state.items():
            if family is not None:
                i = family*2
                env[o[:i]+o[i+2:]].append((bit,o[i:i+2],a))
            else:
                for l in lost:
                    w = prod(comb(x,y) for x,y in zip(o,l))
                    if w:
                        env[tuple(x-y for x,y in zip(o,l))].append(
                            (bit,l,a*sqrt(w/comb(sum(o),t))))
    diff = defaultdict(float)
    for rows in env.values():
        for b,l,a in rows:
            for c,k,v in rows:
                if b<=c:
                    diff[b!=c,l,k] += (-1)**b*a*v
    return float(max(map(abs,diff.values())))


def test():
    out = {}
    for s,p in [(1,1),(2,1),(3,1),(4,1),(4,2)]:
        states = code(s,p)
        family = max(leak(states,family=i) for i in range(3))
        losses = [leak(states,t=i) for i in range(1,4)]
        assert family<1e-12
        assert [x<1e-12 for x in losses]==[i<min(s,3*p) for i in range(1,4)]
        out[f's{s}_power{p}'] = [family,*losses]
    return out

if __name__=='__main__':
    print(test())
