"""Local compatibility graph for arbitrary ring sizes at least seven."""
from itertools import product
from collections import defaultdict
from guard_certificate import jump, matches
import json

def arcs():
    for z in product(range(3),repeat=6):
        x=z[:3]+(1,)+z[3:]
        y=jump(x,3)
        a,b,c,d=matches(x),matches(y,True),matches(x,True),matches(y)
        def rest(bits,i):
            u=0
            for j,t in enumerate(bits):
                if j!=i:u|=t
            return u
        banned=rest(a,2)|rest(b,2)
        for i,j in product(range(5),repeat=2):
            if not c[i] or not d[j]:continue
            on=a[2]|c[i]|d[j]
            off=banned|rest(c,i)|rest(d,j)
            if on&off:continue
            p=(c[i],2-i,x[i+1],a[2])
            q=(a[2],j-2,y[j+1],d[j])
            free=511^(on|off)
            k=free
            while True:
                yield on|k,p,q
                if not k:break
                k=(k-1)&free

def recurrent(edges):
    reach=defaultdict(set)
    for a,b in edges:reach[a].add(b)
    for k in list(reach):
        for i in list(reach):
            if k in reach[i]:reach[i].update(reach[k])
    seen=set()
    for a in list(reach):
        if a not in seen and a in reach[a]:
            S={b for b in reach[a] if a in reach[b]}
            seen.update(S)
            yield S

def test():
    D=defaultdict(set)
    for m,p,q in arcs():D[m].add((p,q))
    out={}
    for mode in ('all','right','sign','both'):
        result={}
        for m in sorted(D):
            def legal(p):
                return (mode not in ('sign','both') or p[2]==1) and (mode not in ('right','both') or p[1]>=0)
            for S in recurrent([(p,q) for p,q in D[m] if legal(p) and legal(q)]):
                if {abs(p[1]) for p in S}=={0,1,2}:
                    result.setdefault(m,[]).append(sorted(S))
        out[mode]=result
    return out
if __name__=='__main__':print(json.dumps(test()))
