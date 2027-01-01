"""Exhaustive support proof for the Pass 13198 zero-neutrino observation.
Only integer arithmetic, sets, and a Hall deficiency certificate.
"""
from itertools import combinations_with_replacement,product
from functools import lru_cache
from collections import Counter
from pathlib import Path
import json

@lru_cache(None)
def mon(d,t):
    return tuple(m for m in combinations_with_replacement(range(1,5),d) if sum(m)%5==t%5)

def mul(x,y):
    return tuple(sorted(x+y))

def defect(cols):
    # Match columns to rows. Reachability from all unmatched columns
    # constructs an explicit subset with fewer neighboring rows.
    owner={}
    def augment(j,seen):
        for i in sorted(cols[j]):
            if i in seen:continue
            seen.add(i)
            if i not in owner or augment(owner[i],seen):
                owner[i]=j
                return True
        return False
    for j in range(len(cols)):augment(j,set())
    U=set(range(len(cols)))-set(owner.values())
    while True:
        neighbors=set().union(*(cols[j] for j in U))
        W=U|{owner[i] for i in neighbors}
        if W==U:break
        U=W
    d=len(U)-len(neighbors)
    assert d==len(cols)-len(owner)
    return d,sorted(U)

def case(s,a,h,cert):
    Q,u,L,N=[(t+s)%5 for t in (a,h-a,-3*a,h+3*a)]
    c=(h+2*s)%5
    nu={mul(x,y) for x in mon(3,L) for y in mon(3,N)}
    U=sorted(set(mon(6,c))-nu)
    Y={(x,y):mul(x,y) for x in mon(3,Q) for y in mon(3,u)}
    f=[mon(3,s-j) for j in (1,2,3,4,0)]+[mon(5,0)]
    allvars={(j,v) for j in range(6) for v in f[j]}
    required={(5,(i,)*5) for i in range(1,5)}
    syz=[{(i-1,v) for i in range(1,5) for v in f[i-1] if mul((i,),v)==m}
         for m in mon(4,s)]
    def rows(t):
        for j in range(6):
            for r in mon(1 if j==5 else 3,t-sum(f[j][0])):
                yield {mul(r,v):(j,v) for v in f[j]}
    blocks=[list(rows(t)) for t in range(5)]
    count=Counter()
    for mask in range(1,1<<len(U)):
        S={v for i,v in enumerate(U) if mask>>i&1}
        edges=[e for e in Y if Y[e] in S]
        if edges and not any(i!=k and j!=l for i,j in edges for k,l in edges):
            count['already_one']+=1
            continue
        flag='high' if edges else 'zero'
        eq=syz+[{var for m,var in row.items() if m in S} for row in blocks[c]]
        live=allvars.copy()
        while True:
            forced=set()
            for row in eq:
                b=row&live
                if len(b)==1:forced.update(b)
            if not forced:break
            live-=forced
        for t,block in enumerate(blocks):
            cols=[{r for r,row in enumerate(block) if row.get(m) in live} for m in mon(6,t)]
            d,witness=defect(cols)
            if (t-2*s)%5 in (2*a%5,-2*a%5) and d>0:
                cert.append([s,a,h,mask,flag,t,d,witness])
                count[flag+'_hall']+=1
                break
        else:
            assert flag=='zero' and required-live,(s,a,h,S,flag)
            cert.append([s,a,h,mask,flag,'pure',min(required-live)[1][0]])
            count['zero_pure']+=1
    assert sum(count.values())==(1<<len(U))-1
    return count

if __name__=='__main__':
    cert=[]
    total=Counter()
    for s,a in product(range(5),range(1,5)):
        for h in (a,5-a):total.update(case(s,a,h,cert))
    assert total==dict(high_hall=1960,already_one=528,zero_hall=36,zero_pure=12)
    print(total,sum(total.values()))
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(counts=total,witnesses=cert),separators=(',',':'))+'\n')
