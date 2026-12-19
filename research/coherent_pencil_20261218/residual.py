"""Resolve a residual subgroup and the K-fixed quotient representation."""
from mmgroup import MM,AutPL
import json
from collections import defaultdict
import numpy as np
def key(x):return x.perm_num,x.cocode
t=json.load(open('twists.json'))['39_support']['(1, 1)']
gs=[AutPL(c,g) for g,c in t['generators']]
Q=[AutPL(0,0)];seen={key(Q[0])}
for x in Q:
    for g in gs:
        y=x*g
        if key(y) not in seen:
            Q.append(y);seen.add(key(y))
assert len(Q)==1536
K={a.cocode for a in Q if not a.perm_num}
N=[i for i in range(4096) if all(key(AutPL(i,0)*g*AutPL(i,0)) in seen for g in gs)]
B=[];span=set(K)
for i in N:
    if i not in span:
        B.append(i);span|={i^j for j in span}
assert span==set(N)
print(len(K),len(N),B,flush=True)
def char(x):
    t,a,b,c=MM(x).chi_G_x0()
    return np.array([a,t-a-b*c,b*c],int)
D=defaultdict(list);tr=[]
for i in range(2**len(B)):
    c=0
    for j,b in enumerate(B):
        if i>>j&1:c^=b
    a=AutPL(c,0)
    S=np.zeros(3,int)
    for h in Q:
        r=char(a*h)
        if not i:D[h.perm_num].append(r)
        S+=r
    assert not (S%len(Q)).any()
    tr.append(S//len(Q))
    print(i,tr[-1],flush=True)
weights=[]
for j in range(len(tr)):
    w=sum((-1)**((i&j).bit_count())*r for i,r in enumerate(tr))
    assert not (w%len(tr)).any() and min(w)>=0
    weights.append((w//len(tr)).tolist())
elts=[]
for g,R in D.items():
    a=sum(R)
    assert len(R)==8 and not (a%8).any()
    elts.append(([int(x)+1 for x in AutPL(0,g).perm],(a//8).tolist()))
assert sum(tr[0])==191
out=dict(K=sorted(K),normalizer_cocodes=len(N),basis=B,traces=np.array(tr).tolist(),weights=weights,quotient=elts)
json.dump(out,open('residual.json','w'),indent=1)
