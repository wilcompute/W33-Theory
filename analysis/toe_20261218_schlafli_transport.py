from pathlib import Path
import json,numpy as np
from itertools import permutations,combinations
from toe_20261217_cone20 import P,D
data=json.loads(Path(__file__).with_name('toe_20261218_rank27.json').read_text())
W=np.array(data['weights'])
pairs=list(combinations(range(5),2))
labels=np.array([[pairs.index(tuple(x)) for x in r] for r in data['site_pairs']])
H=P-(W@D).reshape(-1,40,40)//4
assert np.array_equal(H.sum(0),27*P)
E=W@W.T==6
perm={tuple(pairs.index(tuple(sorted((p[i],p[j])))) for i,j in pairs):p for p in permutations(range(5))}
L={}
for i,j in zip(*np.where(E)):
    assert np.array_equal(H[i]@H[j]@H[i],1296*H[i])
    Z=H[j]@H[i]
    vals=[]
    for r in range(10):
        c=np.flatnonzero(labels[i]==r)[0]
        w=np.flatnonzero(Z[:,c]==324)[0]
        assert np.array_equal(Z[:,c],36*H[j,:,w])
        vals.append(int(labels[j,w]))
    L[i,j]=perm[tuple(vals)]
for i,j in zip(*np.where(W@W.T==8)):
    Z=H[i]@H[j]
    assert np.array_equal(Z,Z.T) and np.trace(Z)==2*72**2
def mul(a,b):return tuple(a[i] for i in b)
T={mul(L[k,0],mul(L[j,k],L[0,j])) for j in np.where(E[0])[0] for k in np.where(E[0]&E[j])[0]}
print(len(T),T)
assert len(T)==10 and all(sum(x!=i for i,x in enumerate(t))==2 for t in T)
A={tuple(range(5))}
while True:
    Z=A|{mul(a,t) for a in A for t in T}
    if Z==A:break
    A=Z
assert len(A)==120
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(order=len(A),links=[[int(i),int(j),p] for (i,j),p in L.items()],generators=sorted(T)),separators=(',',':'))+'\n')
j=np.where(E[0])[0][0]
S=H[0]+H[j]
Q=S@(S-36*np.eye(40,dtype=int))
R=S@(108*np.eye(40,dtype=int)-S)
assert np.array_equal(Q@Q,7776*Q) and np.array_equal(R@R,2592*R)
# 9/4 times reduced resolvent squared = 9 Pminus + 4 Pzero.
K=15*R+4*(7776*np.eye(40,dtype=int)-Q)
from toe_20261217_minor_rank import rank
assert np.trace(Q)==5*7776 and np.trace(R)==5*2592 and not (Q@R).any()
p=1009
curves=[]
for i,k in combinations(range(27),2):
    a=Q@H[i]%p@K%p@H[k]%p@Q%p
    curves.append((a-a.T).ravel())
assert rank(np.array(curves))==10
path=Path(__file__).with_suffix('.json')
record=json.loads(path.read_text())
record.update(curvature_rank=10,midpoint=[0,int(j)],prime=p)
path.write_text(json.dumps(record,separators=(',',':'))+'\n')
