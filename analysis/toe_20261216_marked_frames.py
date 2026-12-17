from itertools import combinations
from collections import Counter
from pathlib import Path
import json
import toe_20261216_adjoint_switch as e

def read(name):
    return json.loads(Path(__file__).with_name(name+'.json').read_text())

def run():
    d=read('toe_20261216_cubic_memory')
    a=e.idx[(0,0,0,0,0,0,3,-3,0)]
    line=lambda i:min(i,e.opp[i])
    roots=[i for i in range(240) if i==line(i)]
    def triangle(i,j):
        return tuple(sorted([line(i),line(j),line(e.idx[tuple(e.R[i]-e.dot[i,j]*e.R[j])])]))
    alltri={triangle(i,j) for i,j in combinations(roots,2) if abs(e.dot[i,j])==1}
    seven=[r for r in roots if not e.dot[a,r]]
    inside={t for t in alltri if set(t)<=set(seven)}
    split=Counter(sum(not e.dot[a,r] for r in t) for t in alltri)
    assert split=={0:28,1:756,3:336}
    mark=[triangle(a,j) for j in d['roots']]
    def perm(r):
        return [mark.index(triangle(a,e.idx[tuple(e.R[x]-e.dot[r,x]*e.R[r])])) for x in d['roots']]
    p={r:perm(r) for r in seven}
    V=d['paulis']
    assert {tuple(g) for g in p.values()}=={tuple(V.index(x^c) if x^c in V else i for i,x in enumerate(V)) for c in range(1,64)}
    support={t:sum(1<<i for i in range(28) if any(p[r][i]!=i for r in t)) for t in inside}
    C=[0]
    for w in d['code_basis']:C.extend([x^w for x in C])
    red=lambda x:min(x^c for c in C)
    M=[sum(1<<i for i in t) for t in d['blocks']]
    labels={}
    for t,w in support.items():
        sets=[sum(1<<i for i in range(28) if w>>i&1 and p[r][i]==i) for r in t]
        assert all(x.bit_count()==6 for x in sets) and len(set(map(red,sets)))==1
        x=red(sets[0])
        assert all((x&c).bit_count()%2==0 for c in C)
        assert sum((-1)**((x&b).bit_count()%2) for b in M)==75
        labels[x]=t
    assert len(labels)==len(set(support.values()))==336
    planes={tuple(sorted((x,y,red(x^y)))) for x,y in combinations(labels,2) if red(x^y) in labels}
    def orth(t,u):return all(e.dot[i,j]==0 for i in t for j in u)
    assert len(planes)==1120
    count=Counter()
    for P in planes:
        tri=[labels[x] for x in P]
        tip,=[i for i in range(28) if all(not (support[t]>>i&1) for t in tri)]
        assert all(orth(t,u) for t,u in combinations(tri+[mark[tip]],2))
        count.update(tri)
    assert set(count.values())=={10}
    assert sum(orth(t,u) for t,u in combinations(inside,2))==3360
    import numpy as np
    V=d['paulis']
    G=np.array([[2 if i==j else int(i==0 or j==0 or V[i]^V[j]^V[0] not in V) for j in range(28)] for i in range(28)])
    G=np.vstack([np.ones(29,int),np.column_stack([np.ones(28,int),G])])
    G[0,0]=2
    assert np.array_equal(G,e.dot[np.ix_([a]+d['roots'],[a]+d['roots'])])
    # Pairings with the seeds determine each point of the span.
    pool=set(map(tuple,G))
    todo=list(pool)
    while todo:
        r=np.array(todo.pop())
        for i in np.flatnonzero(r):
            u=tuple(r-r[i]*G[i])
            if u not in pool:
                pool.add(u)
                todo.append(u)
    assert len(pool)==240 and pool==set(map(tuple,e.dot[:,[a]+d['roots']]))
    # Every root transvection acts compatibly on the binary quotient.
    for r in seven:
        def move(x):return sum(1<<p[r][i] for i in range(28) if x>>i&1)
        assert all(move(x) in C for x in d['code_basis'])
        for x,t in labels.items():
            image=tuple(sorted(line(e.idx[tuple(e.R[i]-e.dot[r,i]*e.R[r])]) for i in t))
            assert labels[red(move(x))]==image
    assert Counter(x^y for x in V for y in V if x!=y)=={x:12 for x in range(1,64)}
    return dict(split=dict(split),roots=len(pool),classes=len(labels),planes=len(planes),
                marked_frames=120*len(planes)//12,incidences=sum(count.values()),
                reference=[labels[red(x)] for x in d['ground'][1:]]+[mark[8]],
                action_tests=len(labels)*len(seven))
if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
