"""All fixed-point-free involutions in the archived cyclic G24 embedding."""
import igraph as ig, json
from collections import Counter
from pathlib import Path
p=Path(__file__)
d=p.parent/'2026-12-10_toe_tomotope_golay_embedding_audit'
G=json.loads((d/'verify.js').read_text().split(',G=')[1].split(';')[0])
def span(g):
    s={0}
    for x in g:s|={x^y for y in s}
    return s
W=span(G)
O=sorted(x for x in W if x.bit_count()==8)
I=range(24)
g=ig.Graph(783,[(i,j+24) for j,w in enumerate(O) for i in I if w>>i&1])
assert g.count_automorphisms()==244823040
gens=[(a[:24],[a.index(i) for i in I]) for a in g.automorphism_group()]
t=tuple([23]+[(-pow(i,-1,23))%23 for i in range(1,23)]+[0])
def image(x,a):return sum(1<<a[i] for i in I if x>>i&1)
assert all(image(x,t) in W for x in G)
Q=[t];seen={t}
for u in Q:
    for a,b in gens:
        v=tuple(a[u[b[i]]] for i in I)
        if v not in seen:seen.add(v);Q.append(v)
print(len(Q))
assert len(Q)==31878
out={}
for name,info in json.loads((d/'results.json').read_text()).items():
    if 'targetBasis' not in info:continue
    B=info['targetBasis'];S=span(B)
    assert len(S)==64 and S<=W
    counts=Counter();best={}
    for u in Q:
        m=sum(1<<i for i in I if i<u[i])
        fixed=sum(all(((x>>i)^(x>>u[i]))&1==0 for i in I if i<u[i]) for x in S)
        preserves=all(image(x,u) in S for x in B)
        counts[fixed,preserves]+=1
        best.setdefault((fixed,preserves),u)
    print(name,counts)
    out[name]={str(k):[n,best[k]] for k,n in sorted(counts.items())}
p.with_suffix('.json').write_text(json.dumps(out,indent=1)+'\n')
