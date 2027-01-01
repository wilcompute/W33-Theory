from pencil import *
from sectors import conf
from collections import Counter
edges=list(it.combinations(range(4),2))
def color(edge):return next(i for i in range(3) if X[edge[0],i]==X[edge[1],i])
A4=[(abs(R),P) for R,P in group if P[0,0]]
def act(P,e):return tuple(sorted(int(P[:,i+1].argmax())-1 for i in e))
def good(seq):
    return all(seq[int(R[:,j].argmax())]==act(P,e) for R,P in A4 for j,e in enumerate(seq))
maps=[seq for seq in it.permutations(edges) if good(seq)]
assert len(maps)==2
base={tuple(map(color,q)) for q in maps}
assert len(base)==1
seeds={tuple(abs(R)@next(iter(base))) for R,P in group}
assert len(seeds)==15
out={}
for j,k in it.permutations(range(3),2):
    states=set()
    for x in seeds:
        assert all(x.count(i)==2 for i in range(3))
        for i in range(6):
            if x[i]!=j:continue
            y=list(x);y[i]=k
            # rename once by multiplicity for comparison with records.py
            states.add(tuple(y.count(v)-1 for v in y))
    assert len(states)==30
    signs=set()
    for y in states:
        l,m,h=[r for r in range(6) if y[r]!=2]
        signs.add(int(conf[l,m]*conf[m,h]*conf[h,l]))
    assert len(signs)==1
    out[f"{j}->{k}"]=signs.pop()
    assert out[f"{j}->{k}"]==(1 if (k-j)%3==1 else -1)
print(out)
(p/'routing.json').write_text(json.dumps(dict(edge_maps=len(maps),balanced_seeds=len(seeds),per_transfer=len(states),signs=out),indent=1)+'\n')