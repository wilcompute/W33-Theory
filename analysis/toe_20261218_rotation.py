import numpy as np,json,itertools
from pathlib import Path
d=json.loads(Path(__file__).with_name('toe_20261218_logical.json').read_text())
B,X,Z=[np.array(d[k]) for k in ['css','logical_X','logical_Z']]
def span(b):return (np.arange(1<<len(b))[:,None]>>np.arange(len(b))&1)@b%2
L=np.vstack([X,B])
A=span(L)
W=A[A.sum(1)==4]
from collections import Counter
def rank(M):
 piv={}
 for r in M:
    x=int(r)
    while x:
        i=x.bit_length()
        if i not in piv:
            piv[i]=x;break
        x^=piv[i]
 return len(piv)
syn=B.T@(1<<np.arange(10))
u=span(B)@ (1<<np.arange(24))
best={}
for i in range(1,16):
 for j in range(1,16):
    if (i&j).bit_count()%2==0:continue
    f=span(X)[i];g=span(Z)[j]
    F=span(B)^f;G=span(B)^g
    F=F[F.sum(1)<=8];G=G[G.sum(1)<=8]
    w=F.sum(1)[:,None]+G.sum(1)-F@G.T
    for d0 in [7,9,11,13,15]:
        ok=False
        for s,t in zip(*np.where(w==d0)):
            m=F[s]*syn+(G[t]*syn<<10)
            if rank(m)==d0-1:
                best[i,j]=[int(d0),F[s].tolist(),G[t].tolist()];ok=True;break
        if ok:break
print(Counter(t[0] for t in best.values()))
import math
assert len(best)==120
counts={}
for (i,j),(n,f,g) in best.items():
    f=np.array(f);g=np.array(g)
    m=(f*syn+(g*syn<<10))
    cols=m[m!=0]
    sums=np.zeros(1,dtype=int)
    for col in cols:sums=np.r_[sums,sums^col]
    assert len(np.unique(sums))==1<<(n-1) and (sums==sums[::-1]).all()
    # Y = i X Z. Convert physical to canonical logical Hermitian Pauli sign.
    phase=int((f@g-(i&j).bit_count())%4)
    assert phase in [0,2]
    best[i,j].append(1-phase)
    k=n//2
    theta=math.pi/8
    # Tune tan(theta) at physical sites for a chosen successful branch k.
    for t in [0,k]:
        angle=math.atan(math.tan(theta)**(1/(n-2*t)))
        a=math.cos(angle)**(n-t)*math.sin(angle)**t
        b=math.cos(angle)**t*math.sin(angle)**(n-t)
        assert abs(b/a-math.tan(theta))<1e-10
        counts[str((n,t))]=math.comb(n,t)*(a*a+b*b)
# Any Pauli phase with even Y parity on 3 data qubits uses the Y catalyst at index 3.
for i,j in itertools.product(range(8),repeat=2):
    if not (i or j):continue
    y=0 if (i&j).bit_count()%2 else 8
    assert (i+y,j+y) in best
print(counts)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(probability=counts,representatives={str(k):v for k,v in best.items()}),separators=(',',':'))+'\n')
