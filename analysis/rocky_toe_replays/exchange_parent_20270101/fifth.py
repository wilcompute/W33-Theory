"""Exact order-five conjugacy class and intersection with the Pass 13193 heights."""
from pathlib import Path
from itertools import product
from collections import Counter
import os,sys,json
import numpy as np
here=Path(__file__).resolve().parent
os.chdir(here.parents[1])
sys.path.insert(0,os.getcwd())
import toe_pass13193_curved as C
def integral(x):
    assert np.max(abs(x-x.round()))<1e-8
    return x.round().astype(int)
s=2/(C.F.ROOT[0]@C.F.ROOT[0])
A=integral(s*C.SIM@C.SIM.T)
R=integral(s*C.SIM@C.F.ROOT.T)
W=integral(s*C.SIM@C.F.W27.T)
assert round(np.linalg.det(A))==3
# Embed the 0,1,2,5 A4 chain into this basis with node 4 commuting.
from itertools import permutations
p=next(p for p in permutations(range(6)) if
      {(i,j) for i in range(6) for j in range(i+1,6) if A[p[i],p[j]]}=={(0,1),(1,2),(2,3),(3,4),(2,5)})
h=np.zeros(6,dtype=int)
h[list(p)]=[0,1,3,0,0,1]
def orbit(h):
    seen={tuple(h)}
    todo=[h]
    while todo:
        x=todo.pop()
        for y in (x-np.diag(x@A))%5:
            if tuple(y) not in seen:
                seen.add(tuple(y))
                todo.append(y)
    return seen
O=orbit(h)
V=np.array(list(product(range(5),repeat=6)))[1:]
un=V@R%5==0
both=un&C.B.HH
cache={}
def good(row):
    if row.sum()!=8: return False
    k=row.tobytes()
    if k not in cache: cache[k]=C.B.index(row) is not None
    return cache[k]
ok=np.array([good(row) for row in both])
inside=np.array([tuple(v) in O for v in V])
d=6+un.sum(1)
def hist(x):
    return dict(sorted(Counter(map(int,x)).items()))
result=dict(simple_order=list(p),simple_roots=C.SIM.tolist(),class_size=len(O),all_turns=hist(d),
            compatible=hist(d[ok]),class_dimensions=hist(d[inside]),class_compatible=hist(d[inside&ok]),
            spectrum27=np.bincount(h@W%5,minlength=5).tolist(),sample=V[inside&ok][:1].tolist())
print({k:v for k,v in result.items() if k!='simple_roots'})
assert len(O)==2160 and (d[inside]==18).all() and ok.sum()==1000 and not (inside&ok).any()
commute=V[((V@A[:,[p[i] for i in (0,1,2,5)]])%5==0).all(1)]
assert len(commute)==24
classes=[O]
result['twists']=[]
for a in (1,2):
    t=np.eye(6,dtype=int)[p[4]]*a
    assert tuple(t) in map(tuple,commute)
    y=(h+t)%5
    B=orbit(y)
    assert all(B.isdisjoint(b) for b in classes)
    classes.append(B)
    mask=np.array([tuple(v) in B for v in V])
    assert mask.sum()==2160 and (d[mask]==16).all() and (mask&ok).sum()==60
    result['twists'].append(dict(power=a,sample=V[mask&ok][0].tolist(),size=len(B),
        compatible=hist(d[mask&ok]),spectrum27=np.bincount(y@W%5,minlength=5).tolist()))
counts=[sum(tuple((h+t)%5) in b for t in [np.zeros(6,dtype=int),*commute]) for b in classes]
assert counts==[5,10,10] and (d==16).sum()==4320
result['commuting_counts']=counts
print(result['twists'])
(here/'fifth.json').write_text(json.dumps(result,indent=2)+'\n')
