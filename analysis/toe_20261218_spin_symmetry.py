"""Sign choices for the Spin lift modulo vertex signs under W(E6)."""
from toe_20261218_spin_cover import M,edges,mul
from itertools import combinations
L={(i,j):tuple(p) for i,j,p in edges}
witness={}
from toe_20261217_cone20 import O,group
from pathlib import Path
import json,numpy as np
d=json.loads(Path(__file__).with_name('toe_20261218_rank27.json').read_text())
W=np.array(d['weights'])
labels=d['site_pairs']
inc=np.array([[i in o for i in range(40)] for o in O])
codes=2**np.arange(36)
lut={x:i for i,x in enumerate(codes@inc)}
lookup={tuple(v):i for i,v in enumerate(W)}
links={(i,j):M[tuple(p)] for i,j,p in edges if i<j}
def edge(i,j):return links[i,j] if i<j else links[j,i].conj().T
# Normalize a spanning tree by vertex gauge.
tree=set()
done={0}
while len(done)<27:
    i,j=next((i,j) for i,j,_ in edges if i in done and j not in done)
    tree.add(tuple(sorted((i,j))))
    done.add(j)
chords=sorted(set(links)-tree)
def mask(i,j):
    e=tuple(sorted((i,j)))
    return 1<<chords.index(e) if e in chords else 0
assert len(chords)==190
def action(a):
    sites=np.array([lut[x] for x in codes@inc[a]])
    target=[lookup[tuple(x[a])] for x in W]
    change=[]
    for i,t in enumerate(target):
        p=[]
        for u in range(5):
            adj=[labels[t][sites[k]] for k in range(40) if u in labels[i][k]]
            p.append(next(iter(set.intersection(*map(set,adj)))))
        assert all(sorted(p[k] for k in labels[i][z])==labels[t][sites[z]] for z in range(40))
        change.append(M[tuple(p)])
    fixed=[i for i,j in enumerate(target) if i==j]
    def equation(i,j):
        k,l=target[i],target[j]
        A=change[j]@edge(i,j)@change[i].conj().T
        B=edge(k,l)
        bit=int(np.linalg.norm(A-B)>1)
        assert np.allclose(A,(-1)**bit*B)
        return mask(i,j)^mask(k,l)^(bit<<190)
    if not witness:
        for i,j,k in combinations(fixed,3):
            if all((u,v) in links for u,v in [(i,j),(j,k),(i,k)]) and (equation(i,j)^equation(j,k)^equation(i,k)):
                trans=mul(L[k,i],mul(L[j,k],L[i,j]))
                r=next(p for p,S in M.items() if S is change[i])
                if sum(x!=v for v,x in enumerate(r))==2 and set(a for a,x in enumerate(trans) if x!=a).isdisjoint(a for a,x in enumerate(r) if x!=a):
                    witness.update(symmetry=a.tolist(),triangle=[i,j,k],transport=trans,local=r)
                    print('witness',i,j,k,r,trans)
                    break
    vertex={0:0}
    while len(vertex)<27:
        for i,j in tree:
            if i in vertex:vertex[j]=vertex[i]^equation(i,j)
            if j in vertex:vertex[i]=vertex[j]^equation(i,j)
    for i,j in chords:
        yield vertex[i]^vertex[j]^equation(i,j)
def solve(g):
    rows={}
    bad=False
    ranks=[]
    for a in g:
        for x in action(a):
            while x:
                k=(x&-x).bit_length()-1
                if k==190:
                    bad=True
                    break
                if k not in rows:
                    rows[k]=x
                    break
                x^=rows[k]
        ranks.append([len(rows),bad])
    return ranks
# Generate the full group explicitly, selecting generators by closure.
def generators(g):
    done={bytes(range(36))}
    tabs=[]
    gen=[]
    for a in g:
        if a.tobytes() in done:continue
        gen.append(a)
        tabs.append(a.tobytes()+bytes(range(36,256)))
        todo=list(done)
        while todo:
            b=todo.pop()
            for tab in tabs:
                t=b.translate(tab)
                if t not in done:done.add(t);todo.append(t)
        if len(done)==len(g):break
    assert len(done)==len(g)
    return gen
g=group()
r={}
for key,h in [('all',g),('vertex',g[(W[0,g]==W[0]).all(1)]),('ovoid',g[g[:,0]==0])]:
    gen=generators(h)
    r[key]=dict(size=len(h),profile=solve(gen),generators=np.array(gen).tolist())
    print(key,r[key]['profile'])
r['fixed_triangle']=witness
Path(__file__).with_suffix('.json').write_text(json.dumps(r,indent=2)+'\n')
