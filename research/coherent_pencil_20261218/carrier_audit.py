"""Independent labeled ring scan of the single-minority sector, timing by nontrivial crossings."""
from itertools import product
from collections import Counter
import json

def event(s):
    n=len(s)
    a,=[x for x in range(3) if s.count(x)==1]
    i=s.index(a)
    j=(i+1)%n
    y=list(s)
    y[i],y[j]=(2*a-s[j])%3,a
    return tuple(y)

def audit(n):
    unseen=set()
    for a in range(3):
        for w in product([x for x in range(3) if x!=a], repeat=n-1):
            if any(min(w.count(i),n-1-w.count(i))<2 for i in w):continue
            for j in range(n):unseen.add(w[:j]+(a,)+w[j:])
    # Counts can become 1 during a sweep. Check entire orbits before claiming closure.
    cycles=Counter()
    tested=len(unseen)
    while unseen:
        x=unseen.pop()
        orbit=[x]
        while True:
            y=event(orbit[-1])
            if y==x:
                cycles[len(orbit)]+=1
                break
            if y not in unseen:break
            unseen.remove(y)
            orbit.append(y)
    return [n,tested,dict(cycles)]
if __name__=="__main__":print(json.dumps([audit(n) for n in range(6,15)]))
