"""Independent tangent-Gram check of the three-boson extremum."""
from pathlib import Path
import json
import numpy as np
from itertools import combinations_with_replacement
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from collections import Counter
from math import factorial,prod

def run():
    d=json.loads(Path(__file__).with_name('toe_20261216_cubic_memory.json').read_text())
    T={tuple(i for i in t if i!=27):s for t,s in zip(d['blocks'],d['signs']) if 27 in t}
    ts=list(T)
    ix={a:i for i,a in enumerate(combinations_with_replacement(range(27),3))}
    triples=[]
    for l,t in enumerate(ts):
        for i in t:
            for j in range(27):
                b=tuple(sorted([k for k in t if k!=i]+[j]))
                triples.append((ix[b],27*i+j,l,prod(factorial(b.count(k)) for k in set(b))))
    r,c,h,w=np.array(triples).T
    # Compute every triangle flux symbolically from shared monomials.
    from collections import defaultdict
    from itertools import combinations
    buckets=defaultdict(list)
    for row,col,line,wt in triples:buckets[row].append((col,line,wt))
    edges={}
    for entries in buckets.values():
        for i,a,w1 in entries:
            for j,b,w2 in entries:
                if i%28 and j%28 and i!=j:
                    assert (i,j) not in edges and w1==w2==1
                    edges[i,j]=(a,b)
    clusters=sorted(set(tuple(sorted({i}|{j for k,j in edges if k==i})) for i in range(729) if i%28))
    assert Counter(map(len,clusters))=={1:270,6:72}
    assert sum(map(len,clusters))==702
    flux=Counter()
    keep=[]
    for group in clusters:
        if len(group)==1:continue
        affected=False
        for i,j,k in combinations(group,3):
            p,q=zip(edges[i,j],edges[j,k],edges[k,i])
            assert len(set(p+q))==6 and np.prod([T[ts[t]] for t in p+q])==-1
            assert sorted(x for a in p for x in ts[a])==sorted(x for a in q for x in ts[a])
            assert len({x for a in p for x in ts[a]})==9
            flux[tuple(sorted((tuple(sorted(p)),tuple(sorted(q)))))] += 1
            affected|=0 in p+q
        if not affected:keep.append(group)
    assert len(flux)==120 and set(flux.values())=={12} and len(keep)==24
    # Project weight differences onto the six diagonal symmetries.
    A=np.array([[int(i in t) for i in range(27)] for t in ts])
    P=np.eye(27)-np.linalg.pinv(A)@A
    roots=[]
    for group in keep:
        v=np.array([P[j%27]-P[j//27] for j in group])
        assert np.allclose(v,v[0])
        roots.append(v[0])
    roots=np.array(roots)
    G=roots@roots.T
    print(np.linalg.matrix_rank(G,tol=1e-8),Counter(np.round(G[0]/G[0,0],6)))
    # Gauge-fix on independent incidence rows over F2.
    def eliminate(rows):
        piv={}
        for idx,row in enumerate(rows):
            while row:
                j=row.bit_length()-1
                if j not in piv:
                    piv[j]=(idx,row)
                    break
                row^=piv[j][1]
        return piv
    piv=eliminate([sum(1<<i for i in t) for t in ts])
    free=sorted(set(range(45))-{i for i,_ in piv.values()})
    assert len(free)==24
    survivors=defaultdict(int)
    groups=[g for g in clusters if len(g)==6]
    def rootsystem(group):
        j=group[0]
        return P[j%27]-P[j//27]
    allroots=np.array(list(map(rootsystem,groups)))
    gram=allroots@allroots.T
    W=np.rint(gram*2/gram[0,0]).astype(int)
    assert np.allclose(gram*2/gram[0,0],W)
    import sympy as sp
    N=sp.Matrix.hstack(*sp.Matrix(A).nullspace())
    projector=N*(N.T*N).inv()*N.T
    D=sp.Matrix([[int(k==g[0]%27)-int(k==g[0]//27) for k in range(27)] for g in groups])
    exact=D*projector*D.T
    assert 2*exact==exact[0,0]*sp.Matrix(W)
    neighborhoods=[sum(1<<int(j) for j in np.flatnonzero(row)) for row in W]
    ranks=Counter()
    for idx,group in enumerate(groups):
        constraints=[]
        for i,j,k in combinations(group,3):
            terms=edges[i,j]+edges[j,k]+edges[k,i]
            constraints.append(sum(1<<u for u,t in enumerate(free) if t in terms))
        R=eliminate(constraints)
        ranks[len(R)]+=1
        kernel=[0]
        for u in range(24):
            if u in R:continue
            mask=1<<u
            for j,(_,row) in sorted(R.items()):
                if (mask&row).bit_count()%2:mask|=1<<j
            kernel.extend([x^mask for x in kernel])
        for mask in kernel:survivors[mask]|=1<<idx
    assert survivors[0]==2**72-1
    def classify(mask):
        parts=[]
        while mask:
            component=0
            front=mask&-mask
            while front:
                j=front.bit_length()-1
                component|=1<<j
                front=(front|neighborhoods[j])&mask&~component
            mask^=component
            labels={2:'A1',6:'A2',12:'A3',20:'A4',24:'D4',30:'A5',40:'D5',72:'E6'}
            parts.append(labels[component.bit_count()])
        return '+'.join(sorted(parts))
    types=Counter(map(classify,survivors.values()))
    types['torus_only']=2**24-len(survivors)
    print(ranks,types)
    def gauge(lines):
        y=sum(1<<j for j in lines)
        # Solve for site flips that clear the 21 pivot equations.
        rhs={}
        piv2={}
        for j in sorted(set(range(45))-set(free)):
            v=sum(1<<i for i in ts[j])
            b=y>>j&1
            while v:
                k=v.bit_length()-1
                if k not in piv2:
                    piv2[k]=v
                    rhs[k]=b
                    break
                v^=piv2[k]
                b^=rhs[k]
        m=0
        for k,v in sorted(piv2.items()):
            m|=(rhs[k]^((v&m).bit_count()%2))<<k
        return sum((((y>>j)&1)^sum((m>>i)&1 for i in ts[j])%2)<<k for k,j in enumerate(free))
    print(Counter(classify(survivors.get(gauge(p+q),0)) for p,q in flux))
    print(Counter(classify(survivors.get(gauge(p),0)) for p,q in flux))
    print(Counter(classify(survivors.get(gauge([j]),0)) for j in range(45)))
    triads=defaultdict(list)
    for p,q in flux:
        triads[gauge(p+q)].append(sorted({i for j in p for i in ts[j]}))
    assert len(triads)==40 and all(len(t)==3 and sorted(sum(t,[]))==list(range(27)) for t in triads.values())
    assert all(classify(survivors[v])=='A2+A2+A2' for v in triads)
    assert len(set(gauge([j]) for j in range(45)))==45
    assert all(classify(survivors[gauge([j])])=='D4' for j in range(45))
    assert all(len(set(np.where(np.abs(W[i])==2)[0]))==2 for i in range(72))
    assert all(np.allclose(np.array([P[j%27]-P[j//27] for j in g]),rootsystem(g)) for g in groups)
    assert all(sum(i in t for t in ts)==5 for i in range(27))
    assert all(len(set(t)&set(u))<=1 for t,u in combinations(ts,2))
    for g in clusters:
        for j in g:
            assert sum(w[c==j])==(6 if len(g)==1 else 5)
    pair_types=Counter(classify(survivors.get(i^j,0)) for i,j in combinations(triads,2))
    print(pair_types)
    from itertools import product
    nodes=list(triads)
    N=np.array([[int(i!=j and i^j not in survivors) for i in nodes] for j in nodes])
    assert np.array_equal(N@N,8*np.eye(40)-2*N+4*np.ones((40,40)))
    points=[x for x in product(range(3),repeat=4) if next((v for v in x if v),0)==1]
    def adj(x,y):
        return int(x!=y and (x[0]*y[1]-x[1]*y[0]+x[2]*y[3]-x[3]*y[2])%3==0)
    symp=np.array([[adj(x,y) for x in points] for y in points])
    lines=[q for q in combinations(range(40),4) if all(symp[i,j] for i,j in combinations(q,2))]
    dual=np.array([[int(x!=y and bool(set(x)&set(y))) for x in lines] for y in lines])
    def triad(g):
        return Counter(sum(g[i]*g[j]*g[k]) for i,j,k in combinations(range(40),3)
                       if not g[i,j]+g[j,k]+g[k,i])
    def iso(G,H,path=(),images=()):
        if len(path)==40:return dict(zip(path,images))
        def buckets(A,s):
            out=defaultdict(list)
            for i in range(40):
                if i not in s:out[tuple(A[i,j] for j in s)].append(i)
            return out
        a,b=buckets(G,path),buckets(H,images)
        if any(len(a[k])!=len(b[k]) for k in a):return None
        key=min(a,key=lambda k:len(a[k]))
        for j in b[key]:
            f=iso(G,H,path+(a[key][0],),images+(j,))
            if f:return f
    print([triad(g) for g in (N,symp,dual)])
    tag='point' if triad(N)==triad(symp) else 'line'
    H=symp if tag=='point' else dual
    f=iso(N,H)
    assert all(N[i,j]==H[f[i],f[j]] for i,j in combinations(range(40),2))
    mapping={nodes[i]:points[f[i]] if tag=='point' else [points[k] for k in lines[f[i]]] for i in f}
    print(tag)
    def test(z):
        # columns x_j d_i C. Their weighted Gram is only 729-square.
        M=coo_matrix((z[h],(r,c)),shape=(len(ix),729)).tocsr()
        G=M.conj().T@coo_matrix((w*z[h],(r,c)),shape=M.shape).tocsr()
        u=np.eye(27).flatten()
        assert np.allclose(G@u,15*u)
        n,blocks=connected_components(abs(G),directed=False)
        print(Counter(np.bincount(blocks)))
        vals=np.concatenate([np.linalg.eigvalsh(G[blocks==i,:][:,blocks==i].toarray()) for i in range(n)])
        vals=np.delete(vals,np.argmin(abs(vals-15)))
        assert np.isclose(vals.sum(),3900) and np.isclose(vals@vals,23400)
        deviations=vals@(vals-6)**2
        rank=1+int(sum(vals>1e-8))
        delta={str(b):float(650*np.exp(-6*b)+78-np.exp(-b*vals).sum()) for b in [.01,.1,1,10]}
        assert min(delta.values())>-1e-9
        return dict(stabilizer=729-rank,excess=round(float(deviations),7),
                    shifted_partition_deficit=delta,
                    spectrum_without_trace={str(k):v for k,v in Counter(np.round(vals,7)).items()})
    z=np.array(list(T.values()))
    a=test(z)
    b=test(z*[-1,*([1]*44)])
    c=test(z*np.exp(1j*np.random.default_rng(13).normal(size=45)))
    assert a['stabilizer']==78 and b['excess']==2304 and c['stabilizer']==6
    return dict(pairs=dict(pair_types),geometry=tag,mapping=mapping,triads=dict(triads),root_types=dict(types),constraint_ranks=dict(ranks),reference=a,flip=b,random=c)
if __name__=='__main__':
    data=run()
    print({k:(v['stabilizer'],v['excess']) for k,v in data.items() if 'stabilizer' in v})
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
