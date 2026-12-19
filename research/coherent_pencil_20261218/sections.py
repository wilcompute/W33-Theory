"""Transport the two binary Golay models by octad incidence, then test Parker sections."""
from octa import *
from mmgroup import mat24
import igraph as ig
from pathlib import Path
source=Path(__file__).resolve().parents[2]/'analysis/toe_20261218_monster.py'
pl={}
exec(source.read_text().split('results=[]')[0],pl)
print(source,list(pl.keys()),flush=True)
def graph(words):
    return ig.Graph(783,[(i+24,j) for i,x in enumerate(words) for j in range(24) if x>>j&1])
std=[mat24.octad_to_vect(i) for i in range(759)]

def canon(L):
    return graph(L).canonical_permutation()
a,b=canon(O),canon(std)
p=[b[a.index(i)] for i in range(24)]
assert {sum(1<<p[j] for j in range(24) if x>>j&1) for x in O}==set(std)
def convert(g):
    return int(mat24.perm_to_m24num([p[g[p.index(i)]] for i in range(24)]))
out=[]
for k,n,S,G in types():
    X=np.array(describe(S,G)['vectors'])
    code={0}
    for i in range(12):
        code|={x^(0xae3<<i | (1<<23)) for x in code}
    signed=[];corrected=[];flips={}
    for g,v in G:
        A=X[list(v)][:,g]*X
        F=sum(1<<int(i) for i in np.flatnonzero(A.sum(axis=0)<0))
        if F==0 or F==2**24-1:signed.append(g)
        if F in code:corrected.append(g)
        flips[g]=F
    for g in corrected:
        for h in corrected:
            gh=tuple(h[i] for i in g)
            assert flips[gh]==flips[g]^sum(((flips[h]>>j)&1)<<i for i,j in enumerate(g))
    groups={'support':[g for g,v in G],'pure':signed,'compensated':corrected}
    if len(G)==192:
        K=PermutationGroup([Permutation(i) for i in describe(S,G)['generators']])
        D=list(K.derived_subgroup().generate_schreier_sims())
        for g in K.generate_schreier_sims():
            if g in D:continue
            B=PermutationGroup(D+[g])
            name='half'+str(sum(x.order()==3 for x in B.generate_schreier_sims()))
            gens={tuple(x.array_form) for x in B.generate_schreier_sims()}
            if any(set(l)==gens for l in groups.values()):continue
            groups[name+str(len(groups))]=sorted(gens)
    for label,L in groups.items():
        t=pl['test'](dict(index=str(k)+'_'+label,size=n,stabilizer=sorted(map(convert,L))))
        t['common_with_compensated']=len(set(L)&set(corrected))
        out.append(t)
        print(t['index'],len(L),t['split'],t.get('fixed196883'),flush=True)
Path('sections.json').write_text(json.dumps(dict(mapping=p,tests=out),indent=2))
