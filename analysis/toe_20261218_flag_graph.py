"""Independent uncolored flag and erased-rank automorphism check via BLISS."""
from pathlib import Path
import json,igraph as ig
from itertools import combinations
def perm(s):
    a=list(range(12))
    for x,y in s:a[x-1],a[y-1]=y-1,x-1
    return a
r=list(map(perm,[[(5,10),(6,9),(7,12),(8,11)],[(1,6),(2,5),(3,8),(4,7)],[(5,9),(6,10),(7,11),(8,12)],[(5,8),(6,7),(9,12),(10,11)]]))
F=[(tuple(range(12)),0)]
edges=[]
for i,(x,b) in enumerate(F):
    for j in range(4):
        y=(tuple(x[k] for k in r[j if j<2 else 2+b]),b) if j<3 else (x,1-b)
        if y not in F:F.append(y)
        if i<F.index(y):edges.append((i,F.index(y),j))
assert len(F)==192 and len(edges)==384
g=ig.Graph(192,[(i,j) for i,j,c in edges])
h=ig.Graph(576,[(i,k+192) for k,(a,b,c) in enumerate(edges) for i in (a,b)])
def count(p):return h.count_automorphisms(color=[0]*192+[1+p[c] for _,_,c in edges])
patterns=[str(i)+str(j)+str(k)+str(l) for i in [0] for j in range(2) for k in range(j+2) for l in range(max(j,k)+2)]
d={p:count(list(map(int,p))) for p in patterns}
assert d['0123']==96 and d['0000']==g.count_automorphisms()
print(d)
Path(__file__).with_suffix('.json').write_text(json.dumps(d,indent=1)+'\n')
