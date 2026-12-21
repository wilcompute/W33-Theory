"""Local exchange schedule. All addresses are inferred from the current word."""
import json
from itertools import accumulate,product
from math import gcd,lcm
from collections import Counter
from pathlib import Path
from eta_flags import build
from event_vacuum import cycles

def seed(K):
    assert min(K)>0 and len(K)%3==2
    d=list(map(int,'10'+'212'.join('0'*k for k in K)+'210'))
    assert sum(d)%3==0
    return tuple(a%3 for a in accumulate([0]+d[:-1]))

def step(x):
    n=len(x)
    d=[(b-a)%3 for a,b in zip(x,x[1:]+x[:1])]
    types=[3*(-d[i-1]*s%3)+(1+d[(i+1)%n]*s)%3 if s else -1 for i,s in enumerate(d)]
    i,=[i for i,k in enumerate(types) if k in (1,6,7)]
    back,=[j for j,k in enumerate(types) if k in (5,1,2)]
    k,s=types[i],d[i]
    bond={1:int(d[(i+2)%n]==s),6:2,7:1}[k]
    y=list(x)
    y[i],y[(i+1)%n]=(2*x[i]-x[(i+1)%n])%3,x[i]
    return (i,k,s,bond),tuple(y),back

def trace(K):
    x=seed(K)
    log=[]
    for _ in range(sum(K)+4*len(K)):
        e,x,_=step(x)
        assert step(x)[2]==e[0] and e[2]==1
        log.append(e)
    assert x==tuple((a+1)%3 for a in log_rotate(seed(K),2))
    assert [e[1] for e in log]==[v for k in K for v in [1]+[7]*k+[6,1,6]]
    assert [e[3] for e in log]==[v for k in K for v in [0]+[1]*k+[2,1,2]]
    return log,x

def log_rotate(x,j):return x[j:]+x[:j]

def audit():
    for m in (2,5,8):
        for K in product((1,2),repeat=m):trace(K)
    sample=[]
    for n in list(range(11,32))+[63,128,257]:
        L,_=trace([n-9,1])
        tags=[v[1] for v in L]
        assert all(log_rotate(tags,j)!=tags for j in range(1,n))
        sample.append([n,n*lcm(n//gcd(2,n),3)])
    x=seed([3,1])
    corrupt=Counter()
    for _ in range(72):
        for j in range(12):
            for t in (1,2):
                y=x[:j]+((x[j]+t)%3,)+x[j+1:]
                try:step(y)
                except ValueError:corrupt["fails_local_degree"]+=1
                else:corrupt["passes_local_degree"]+=1
        x=step(x)[1]
    assert x==seed([3,1])
    R=build()[-1]
    V=json.loads(Path(__file__).with_name("flag_register.json").read_text())["register"]
    assert all([(3-a)%3 for a in v]==V[R[3][i]] for i,v in enumerate(V))
    signs=Counter()
    for C in cycles():
        S={step(tuple(map(int,x)))[0][2] for x in C}
        h,=S
        signs[h]+=1
    def orient(i,s):return i if s==1 else R[3][i]
    def lift(i,s,r):return orient(r[orient(i,s)],s)
    for i,s,r in product(range(192),(1,2),R):
        assert lift(R[3][i],3-s,r)==R[3][lift(i,s,r)]
        assert lift(lift(i,s,r),s,r)==i
    return dict(periods=sample,twelve=trace([3,1])[0],cycle_signs=signs,
        flips=corrupt,flag_checks=1536,binary_programs=292)
if __name__=='__main__':print(json.dumps(audit()))
