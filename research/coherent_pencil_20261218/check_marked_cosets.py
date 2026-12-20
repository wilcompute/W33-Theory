"""Independent brute force over all 3^12 vectors, then orthogonal triples."""
from pathlib import Path
import json
import numpy as np,itertools as it,collections
def words(n):return np.array(list(it.product(range(3),repeat=n)),dtype=int)
B=np.array([[1,1,1,0],[0,1,-1,1]])
A=np.vstack([np.ones(12,int),np.kron(B,[1,-1,0])])%3
W=words(12)
V=W[((W@A.T%3==0).all(1))&((W*W).sum(1)%3==0)]
H=words(3)@A%3
def key(x):return tuple(((H+x)%3@3**np.arange(12)).tolist())
P=np.array([v for v in V if key(v)[0]==min(key(v)+key(-v)) and v.any()])
print(len(P))
D=P@P.T%3
counts=collections.Counter()
seen=set()
for i,j,k in it.combinations(range(len(P)),3):
 if D[i,j] or D[i,k] or D[j,k]:continue
 Q=words(3)@P[[i,j,k]]%3
 if any((Q[1:]==h).all(1).any() for h in H):continue
 L=((Q[:,None]+H)%3).reshape(-1,12)
 tag=tuple(sorted(L@3**np.arange(12)))
 if tag in seen:continue
 seen.add(tag)
 n=(L!=0).sum(1)
 counts[int(sum(n==3)),int(sum(n==12)),int(np.prod(L-3*(L==2),axis=1).sum())]+=1
print(counts)
assert len(P)==130 and counts=={(8,16,0):56,(0,24,24):24}
data=json.loads(Path(__file__).with_name("marked_peres.json").read_text())
for rows in data["generators"]:
    generator=np.array([list(map(int,row)) for row in rows])
    seen.remove(tuple(sorted((words(6)@generator%3)@3**np.arange(12))))
assert not seen
