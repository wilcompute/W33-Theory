from pathlib import Path
from itertools import combinations
import numpy as np,json
p=list(combinations(range(5),2))
links=json.loads(Path(__file__).with_name('toe_20261218_schlafli_transport.json').read_text())['links']
A=np.zeros((270,270),int)
E=np.zeros((27,27),int)
for i,j,h in links:
 E[i,j]=1
 for u,(a,b) in enumerate(p):
    v=p.index(tuple(sorted((h[a],h[b]))))
    A[10*j+v,10*i+u]=1
assert (A==A.T).all()
w=np.linalg.eigvalsh(A)
print(np.unique(w.round(7),return_counts=True))
R=A.reshape(27,10,27,10)
d=json.loads(Path(__file__).with_name('toe_20261218_rank27.json').read_text())
Y=np.array([[p.index(tuple(u)) for u in q] for q in d['site_pairs']])
for t in Y.T[:2]:
 b=np.arange(27)*10+t
 print('native',A[np.ix_(b,b)].sum()/2)
s=np.array([1,4,7,8,8,6,8,7,8,6,0,0,0,0,3,0,3,4,8,4,0,3,9,9,8,8,1])
b=np.arange(27)*10+s
print(A[np.ix_(b,b)].sum(1))
I=np.eye(270,dtype=int)
D=I
for t in [-4,-2,-1,2,4,8]:
    D=D@(A-t*I)
assert np.all(D==np.prod([20,18,17,14,12,8])//270) and (A.sum(0)==16).all()
from toe_20261218_spin_cover import rep
for a,b0 in p:
    h=list(range(5))
    h[a],h[b0]=b0,a
    assert np.allclose(np.linalg.eigvalsh((np.eye(5)-5*rep(h))/2),[-2]*3+[3]*2)
charges=[-2,-2,-2,3,3]
from collections import Counter
cnt=Counter(sum(c) for i in (0,2,4) for c in combinations(charges,i))
assert cnt=={0:1,1:6,-4:3,6:1,2:3,-3:2}
assert all(sum(n*q**k for q,n in cnt.items())==0 for k in (1,3))
assert 2*1-4+2==3*1-3==0
score=int(A[np.ix_(b,b)].sum()//2)
assert score==96
out=dict(charges=dict(cnt),matched=score,assignment=s.tolist(),upper=118,edges=216)
print(out)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
