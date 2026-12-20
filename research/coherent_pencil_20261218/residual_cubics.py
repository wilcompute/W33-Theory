"""All subgroups of the graph S4 against the paired G162 symmetry."""
from level_twelve import *
from collections import Counter
def run():
    I=np.eye(3);J=I[:,[0,2,1]];w=np.exp(2j*np.pi/3);D=np.diag([1,w,w])
    M=closure([np.diag([1,-1,-1]),X(3),J])
    idx={key(m):i for i,m in enumerate(M)}
    table=[[idx[key(a@b)] for a in M] for b in M]
    groups=[frozenset([0])];gens=[[]]
    for h,gg in zip(groups,gens):
        for a in range(24):
            if a in h:continue
            q=[0]
            for x in q:
                for y in gg+[a]:
                    if table[x][y] not in q:q.append(table[x][y])
            if frozenset(q) not in groups:
                groups.append(frozenset(q));gens.append(gg+[a])
    assert len(groups)==30
    paired=[np.kron(I,X(3)),np.kron(I,Z(3)),np.kron(D,D),np.kron(np.diag([1,1,-1]),J)]
    def surviving(mats):
        links=[]
        for g in mats:
            p=abs(g).argmax(0);links.append((p,g[p,np.arange(9)]))
        seen={};terms=[]
        for v in itertools.combinations_with_replacement(range(9),3):
            if v in seen:continue
            q=[v];seen[v]=1;ok=True
            for a in q:
                for p,c in links:
                    b=tuple(sorted(p[list(a)]))
                    phase=seen[a]*np.prod(c[list(a)])
                    if b not in seen:seen[b]=phase;q.append(b)
                    elif abs(phase-seen[b])>1e-8:ok=False
            if ok:terms.append(''.join(str(x//3) for x in v)+'/'+''.join(str(x%3) for x in v))
        return terms
    rows=[]
    for h,g in zip(groups,gens):
        terms=surviving(paired+[np.kron(M[i],I) for i in g])
        rows.append(dict(order=len(h),gens=[M[i].real.astype(int).tolist() for i in g],terms=terms))
    return dict(hist=dict(Counter(str((r['order'],len(r['terms']))) for r in rows)),rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))