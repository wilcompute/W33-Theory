"""Find all free logical vector orbits and synthesize the flag action equivariantly."""
import numpy as np
from pathlib import Path
import json
from collections import Counter
from marked_peres import words,reduce_rows
from eta_flags import build,lines,isos,image
from lift_split import close

root=Path(__file__).parent
def read(x):return json.loads((root/(x+'.json')).read_text())
def main():
    cert=read('logical_lift')
    split=read('lift_split')
    B=np.array(cert['basis'])
    gens=[np.array(x['matrix']) for x in split['generators']]
    reps={tuple(p):np.array(m,dtype=int) for p,m in cert['actions']}
    assert len(reps)==96
    allM=np.array([s*m%3 for m in reps.values() for s in (1,2)])
    todo=set(map(tuple,words(6)))
    orbits=[]
    while todo:
        orb=set(map(tuple,min(todo)@allM%3))
        assert orb<=todo
        todo-=orb
        orbits.append(sorted(orb))
    free,=[o for o in orbits if len(o)==192]
    free=np.array(free)
    norm=(np.square(free@B).sum(1)%3)
    assert sorted(map(int,np.bincount(norm)))==[0,96,96]
    e,t,h,F,R=build()
    m=next(isos(lines,read("reye_intersections")[0]))
    acts=[]
    stars=[tuple(i for i,(pair,s) in enumerate(e) if j in pair) for j in range(4)]
    for p in reps:
        u=tuple(m.index(p[i]) for i in m)
        def induced(obj):
            return [obj.index(image(u,c)) for c in obj]
        maps=(induced(stars),u,induced(lines),induced(t+h))
        perm=[F.index(tuple(y[x] for y,x in zip(maps,f))) for f in F]
        assert all(perm[r[i]]==r[perm[i]] for i in range(192) for r in R)
        acts.append(perm)
    assert len({p[0] for p in acts})==96
    # Check every possible equivariant base vector for each of the two sections.
    # Odd/even components are separated by the central involution.
    samples=[]
    tables=[]
    for signs in split['sections']:
        subgroup=close([s*g%3 for s,g in zip(signs,gens)])
        M=np.array([x if x.tobytes() in subgroup else 2*x%3 for x in reps.values()])
        MM=np.concatenate([M,2*M%3])
        P=np.array([p[0] for p in acts]+[R[3][p[0]] for p in acts])
        assert len(set(P))==192
        table=(free[:,None,:]@MM.transpose(1,0,2).reshape(6,-1)%3).reshape(192,192,6)[:,P.argsort()]
        assert np.array_equal(table[:,list(R[3])],(-table)%3)
        assert all(np.array_equal(table[0]@a%3,table[0,perm]) for a,perm in zip(M,acts))
        # Each possible map on a fixed list of vectors sorted lexicographically.
        order=np.argsort(table@3**np.arange(5,-1,-1),axis=1)
        Y=np.concatenate([np.take_along_axis(table[:,list(r)],order[:,:,None],axis=1) for r in R],axis=2)
        samples.append(Y)
        tables.append(table)
    Y=np.concatenate(samples)
    exps=sorted(map(tuple,words(6)),key=sum)
    features=np.prod(free[:,None,:]**np.array(exps)[None,:,:],axis=2)%3
    targets=Y.transpose(1,0,2).reshape(192,-1)
    # Residualize against successive independent monomials.
    pending=np.ones((len(Y),4),bool)
    degree=np.zeros_like(pending,int)
    count=0
    for i,a in enumerate(exps):
        col=features[:,i].copy()
        if col.any():
            k=np.flatnonzero(col)[0]
            v=col[:,None]*col[k]%3
            features[:,i:]=(features[:,i:]-v*features[k,i:])%3
            targets=(targets-v*targets[k])%3
            count+=1
        if i==len(exps)-1 or sum(exps[i+1])!=sum(a) or count==192:
            pending_now=targets.reshape(192,len(Y),4,6).any(axis=(0,3))
            degree[pending&~pending_now]=sum(a)
            pending=pending_now
        if not pending.any():break
    assert not pending.any()
    best=int(np.argmin(degree.sum(1)))
    row=tables[best//192][best%192]
    assert degree[best].tolist()==[5,5,5,1]
    assert np.array_equal(row@np.eye(6,dtype=int)*2%3,row[list(R[3])])
    # Independent interpolation from scratch for the returned table.
    ff=np.prod(row[:,None,:]**np.array(exps)[None,:,:],axis=2)%3
    for d in [4,5]:
        design=ff[:,[sum(a)<=d for a in exps]]
        r=len(reduce_rows(design))
        for adj in R[:3]:
            assert (len(reduce_rows(np.hstack([design,row[list(adj)]])))==r)==(d==5)
    print(json.dumps(dict(orbits=sorted(map(len,orbits)),norms=np.bincount(norm).tolist(),
        degree_counts={str(x):v for x,v in Counter(map(tuple,degree.tolist())).items()},
        register=row.tolist(),section=split["sections"][best//192])))
if __name__=='__main__':main()
