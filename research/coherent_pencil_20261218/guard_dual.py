"""Cyclic quotient by translations. Compare the two travel directions and charge sectors."""
from itertools import product,accumulate
from collections import Counter
from event_vacuum import cycles
from guard_certificate import matches,jump,bit
import json

def dual(d):
    return tuple(((-1)**i*d[-i])%3 for i in range(len(d)))
def diff(x):
    return tuple((int(b)-int(a))%3 for a,b in zip(x,x[1:]+x[:1]))
def charge(x):
    return sum((-1)**i*int(a) for i,a in enumerate(x))%3
def active(d,m):
    return [i for i,b in enumerate(matches((d[-1],)+d+(d[0],))) if b&m]
def main():
    for a,s,b in product(range(3),repeat=3):
        assert bool(bit(a,s,b)&194)==bool(bit(-b,s,-a)&67)
    found=set()
    source=set()
    for C in cycles():
        for row in C:
            x=tuple(map(int,row))
            d=diff(x)
            t=dual(d)
            assert dual(t)==d and sum(t)%3==charge(x)
            i,=active(d,194)
            j,=active(t,67)
            assert j==(-i)%12 and t[j]==(-1)**i*d[i]%3
            # central move on a cyclic array
            def move(w,k):
                a=list(w)
                a[k-1]=(w[k-1]-w[k])%3
                a[(k+1)%12]=(w[(k+1)%12]+w[k])%3
                return tuple(a)
            assert dual(move(d,i))==move(t,j)
            if sum(t)%3:continue
            source.add(d)
            for c in range(3):
                y=tuple(a%3 for a in accumulate([c]+list(t[:-1])))
                assert diff(y)==t and charge(y)==0
                found.add(y)
    assert len(source)==432 and len(found)==1296
    lengths=Counter()
    while found:
        x=min(found)
        y=x
        l=0
        while True:
            found.remove(y)
            j,=active(diff(y),67)
            z=list(y)
            z[j],z[(j+1)%12]=(2*y[j]-y[(j+1)%12])%3,y[j]
            y=tuple(z)
            l+=1
            if y==x:break
        lengths[l]+=1
    print(json.dumps(dict(neutral_differences=len(source),opposite_cycles=lengths)))
if __name__=='__main__':main()
