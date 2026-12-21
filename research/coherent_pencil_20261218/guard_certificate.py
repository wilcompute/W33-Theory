"""Finite necessary conditions for a traveling repeated Hurwitz exchange."""
from itertools import product
import json

def bit(a,s,b):
    return 1<<(3*(-a*s%3)+(1+b*s)%3) if s else 0

def matches(d,reverse=False):
    # An inverse match tests the forward guard on the predecessor.
    return [bit(a+s if reverse else a,s,b-s if reverse else b)
            for a,s,b in zip(d,d[1:],d[2:])]

def jump(d,j,sign=1):
    y=list(d)
    y[j-1]=(d[j-1]-sign*d[j])%3
    y[j+1]=(d[j+1]+sign*d[j])%3
    return tuple(y)

def certify():
    # Observe the state before, between and after two hits at index 3.
    result={}
    for z in product(range(3),repeat=6):
        d=z[:3]+(1,)+z[3:]
        u=jump(d,3)
        v=jump(u,3)
        F,B=[list(map(lambda x:matches(x,r),(d,u,v))) for r in [False,True]]
        for prev,nxt in product((1,2),repeat=2):
            i,j=3-prev,3+nxt
            if d[i]!=1 or v[j]!=1:continue
            on=off=0
            for bits,index in zip(F+B,[3,3,j,i,3,3]):
                on|=bits[index-1]
                for k,b in enumerate(bits,1):
                    if k!=index:off|=b
            if on&off:continue
            for m in range(1,512):
                if m&on==on and not m&off:
                    result.setdefault(m,[]).append((''.join(map(str,d)),prev,nxt))
    return result
if __name__=='__main__':
    result=certify()
    print(json.dumps(result,sort_keys=True))
