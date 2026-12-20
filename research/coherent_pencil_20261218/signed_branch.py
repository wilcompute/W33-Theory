"""Branch the signed lift over all eight characters of its cocode kernel."""
from mmgroup import AutPL,MM
import json,numpy as np
from collections import Counter
t=json.load(open('twists.json'))['39_support']['(1, 1)']
gs=[AutPL(c,g) for g,c in t['generators']]
Q=[AutPL(0,0)]
def key(x):return x.perm_num,x.cocode
seen={key(Q[0])}
for x in Q:
    for g in gs:
        y=x*g
        if key(y) not in seen:seen.add(key(y));Q.append(y)
assert len(Q)==1536
K=sorted(x.cocode for x in Q if x.perm_num==0)
assert all(K[i]^K[j]==K[i^j] for i in range(8) for j in range(8))
W=np.array([[(-1)**((i&j).bit_count()) for i in range(8)] for j in range(8)])
def char(x):
    t,a,b,c=MM(x).chi_G_x0()
    return [int(a),int(t-a-b*c),int(b*c)]
def perm(g):return tuple(int(v)+1 for v in g.perm)
reps={}
for x in Q:reps.setdefault(perm(x),x)
assert len(reps)==192
lift=[AutPL(k,0) for k in K]
def dual(x):
    p=[K.index((x*g*x**-1).cocode) for g in lift]
    return [W.tolist().index(row[p].tolist()) for row in W]
orbits=set(tuple(sorted(set(dual(x)[i] for x in reps.values()))) for i in range(8))
D={};signed={}
for p,x in reps.items():
    T=np.array([char(g*x) for g in lift])
    Z=W@T
    assert not (Z%8).any()
    D[p]=Z//8;signed[p]=T
    for i,j in enumerate(dual(x)):
        if i!=j:assert not D[p][i].any()
dim=D[tuple(range(1,25))]
assert dim.sum()==196883
rows=[]
for pair in json.load(open('fusion.json'))['witnesses']:
    p,q=tuple(pair['first']),tuple(pair['second'])
    def data(p):
        return dict(coset=signed[p].sum(1).tolist(),dual=dual(reps[p]),sectors=D[p].sum(1).tolist())
    a,b=data(p),data(q)
    rows.append(dict(cycle=pair['cycle'],a=a,b=b,shared=sorted(set(a['coset'])&set(b['coset']))))
out=dict(kernel=K,orbits=sorted(orbits),dims=dim.tolist(),witnesses=rows)
print(out)
json.dump(out,open('signed_branch.json','w'),indent=2)
