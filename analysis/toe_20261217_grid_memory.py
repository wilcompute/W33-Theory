"""Deterministic CSS extension of the grid code and energy barriers."""
from pathlib import Path
import json
from collections import Counter,defaultdict
from itertools import combinations

def pivots(rows):
    p={}
    for x in rows:
        while x:
            j=x.bit_length()-1
            if j not in p:p[j]=x;break
            x^=p[j]
    for j in sorted(p):
        for i in p:
            if i>j and p[i]>>j&1:p[i]^=p[j]
    return p
def span(rows):
    s=[0]
    for x in rows:s.extend([a^x for a in s])
    return s
def syn(x,B):return sum(((x&y).bit_count()%2)<<i for i,y in enumerate(B))
def select(i,C):return xor(C[j] for j in range(len(C)) if i>>j&1)
def xor(L):
    x=0
    for v in L:x^=v
    return x
def quads(columns):
    pairs=defaultdict(list)
    for i,j in combinations(range(120),2):pairs[columns[i]^columns[j]].append((1<<i)|(1<<j))
    return {x^y for pool in pairs.values() for x,y in combinations(pool,2)}
def barrier(word,checks):
    cols=[syn(1<<i,checks) for i in range(120) if word>>i&1]
    syndrome=span(cols)
    assert syndrome[-1]==0
    costs=[0]
    for i in range(1,len(syndrome)):
        best=len(checks)+1
        left=i
        while left:
            bit=left&-left
            best=min(best,costs[i^bit])
            left^=bit
        costs.append(max(best,syndrome[i].bit_count()))
    return costs[-1]
def run():
    data=json.loads(Path(__file__).with_name('toe_20261217_cubic_oscillator.json').read_text())
    words=[sum(1<<j for j,g in enumerate(data['grids']) if i in g) for i in range(45)]
    C=list(pivots(words).values())
    H=pivots([syn(x,C) for x in C])
    hull=[C[i]^xor(C[j] for j,x in H.items() if x>>i&1) for i in range(24) if i not in H]
    assert len(hull)==10 and all(not syn(x,C) for x in hull)
    z=[syn(1<<i,hull) for i in range(120)]
    assert Counter(Counter(z).values())=={3:40} and not any(z[i]^z[j] in z for i,j in combinations(range(120),2))
    cols=[syn(1<<i,C) for i in range(120)]
    dual=sorted(quads(cols))
    assert len(dual)==540 and len(pivots(dual))==96
    collisions=[cols[i]^cols[j] for i,j in combinations(range(120),2) if z[i]==z[j]]
    pool=span([sum(((x>>i)&1)<<j for j,x in enumerate(collisions)) for i in H])
    high=[w for w in pool if w.bit_count()==80]
    assert len(pool)==16384 and len(high)==216 and max(map(int.bit_count,pool))==80
    assert all((x|y).bit_count()<120 for x,y in combinations(high,2))
    extras=[390,156,11374]
    assert (pool[390]|pool[156]|pool[11374]).bit_count()==120
    extra=[min((select(y,[C[j] for j in H])^v for v in span(hull)),key=int.bit_count)
           for y in extras]
    X=hull+extra
    assert len(pivots(X))==13
    xx=[syn(1<<i,X) for i in range(120)]
    assert len(set(xx))==120 and 0 not in xx
    logical_z=sorted(quads(xx)-set(dual))
    logical_x=[x for x in words if len(pivots(X+[x]))>13]
    print(len(logical_x),len(logical_z),len(quads(xx)))
    assert logical_x and logical_z
    small=[x for x in span(hull) if x.bit_count()==36]
    assert len(pivots(small))==10
    checks=small+extra
    # Distinct syndromes for all 360 weight-one Pauli errors
    table={}
    for i in range(120):
        for a,b in [(0,1),(1,0),(1,1)]:
            s=(syn(a<<i,dual),syn(b<<i,checks))
            assert s!=(0,0) and s not in table
            table[s]=[i,a,b]
    print(list(map(int.bit_count,extra)),len(small),len(logical_z),len(logical_x),flush=True)
    bz=Counter(barrier(x,checks) for x in logical_z)
    bx=barrier(logical_x[0],dual)
    start=min(syn(1<<i,checks).bit_count() for i in range(120))
    assert start==min(bz)==12 and all(syn(1<<i,dual).bit_count()==18 for i in range(120))
    assert len(table)==360 and not any(syn(x,dual) for x in checks)
    import math
    mean={str(beta):360/sum(math.exp(-beta*(x.bit_count()+y.bit_count())) for x,y in table) for beta in [0,.2,.5,1,2]}
    return dict(mean_first_move=mean,extra=extra,X=checks,Z=dual,logical_z=len(logical_z),logical_x=len(logical_x),
                z_barriers=dict(bz),x_path=bx,x_first=18,z_first=start,k=11,
                decoder={str(x)+','+str(y):v for (x,y),v in table.items()})
if __name__=='__main__':
    result=run()
    print({k:v for k,v in result.items() if k not in ['X','Z','decoder']})
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
