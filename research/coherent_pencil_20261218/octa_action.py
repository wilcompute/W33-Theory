"""Adapt graph_aut enumeration to the group acting on the twelve color lines."""
from graph_aut import linear
from graph_flavor import support
import itertools,json,numpy as np
from collections import Counter
def run():
    edges=np.array(json.load(open('shell_edges.json')))
    A=np.zeros((128,128),int);A[tuple(edges.T)]=1;A=A+A.T
    H,S=support(A);X=np.c_[H,S];vertices=set(map(tuple,X))
    adj=(abs(S).T@abs(S))>0;np.fill_diagonal(adj,False)
    B=sorted({tuple(np.flatnonzero(row)) for row in adj})
    G=(np.array([adj[i[0],:] for i in B])[:,[i[0] for i in B]]).astype(int)
    D=np.einsum('ni,nj,nk->ijk',H,S,S)//4
    eqs=[(h,i,j) for h,i,j in zip(*D.nonzero()) if i<j]
    masks=[(1<<int(h))|(1<<int(4+i))|(1<<int(4+j)) for h,i,j in eqs]
    red=list(linear(masks));dim=20-sum(j is not None for j,_ in red)
    free=sorted(set(range(20))-{j for j,_ in red})
    chi=np.linalg.multi_dot(list(D)).diagonal()
    L=np.array([a@b for a,b in itertools.combinations(D,2)])
    index={}
    lines=[]
    for i,j in itertools.combinations(np.where(chi==1)[0],2):
        for s in (-1,1):
            a=np.eye(16)[i]+1j*s*np.eye(16)[j]
            if not np.isclose(np.linalg.norm((L@a)@a.conj())**2,8):continue
            Y=D@a
            P=Y.T@Y.conj()/4
            if not any(np.allclose(P,Q) for Q in lines):lines.append(P)
            ix=next(k for k,Q in enumerate(lines) if np.allclose(P,Q))
            index[i,j,s]=index[j,i,-s]=ix
    assert len(lines)==12
    M=np.round(np.einsum('aij,bji->ab',lines,lines).real/2,8)
    groups=Counter();total=0
    refs={v:k for k,v in index.items()}
    for hp in itertools.permutations(range(4)):
        for bp in itertools.permutations(range(4)):
            if not np.array_equal(G[np.ix_(bp,bp)],G):continue
            def maps(a,b):
                # One choice of image of a single left vertex forces both sides by the Latin table.
                f=lambda i,j:int(np.argmax(abs(D[:,i,j])))
                i=B[a][0];j=B[b][0]
                for u in B[bp[a]]:
                    p={k:next(t for t in B[bp[b]] if f(u,t)==hp[f(i,k)]) for k in B[b]}
                    p.update({k:next(t for t in B[bp[a]] if f(t,p[j])==hp[f(k,j)]) for k in B[a]})
                    yield p
            ab=[(i,j) for i,j in zip(*G.nonzero()) if i<j]
            for p,q in itertools.product(*(maps(*x) for x in ab)):
                p.update(q)
                rhs=0
                for k,(h,i,j) in enumerate(eqs):
                    r=D[hp[h],p[i],p[j]]
                    if not r:break
                    if r!=D[h,i,j]:rhs|=1<<k
                else:
                    if any((rhs&r).bit_count()%2 for j,r in red if j is None):continue
                    if chi[p[0]]!=chi[0]:continue
                    for u in range(2**dim):
                        z=sum(((u>>i)&1)<<j for i,j in enumerate(free))
                        for j,row in red:
                            if j is None:continue
                            m,r=row;z|=(((m&z).bit_count()+(rhs&r).bit_count())%2)<<j
                        def image(i,j,s):
                            return index[p[i],p[j],s*(-1)**(((z>>(4+int(i)))^(z>>(4+int(j))))&1)]
                        perm=tuple(image(*refs[k]) for k in range(12))
                        assert all(image(*k)==perm[v] for k,v in index.items())
                        groups[perm]+=1;total+=1
    assert total==24576
    comps=[tuple(np.flatnonzero((M@M)[0]>0)),tuple(np.flatnonzero((M@M)[0]==0))]
    hist=Counter()
    for g in groups:
        assert np.allclose(M[np.ix_(g,g)],M)
        swap=int(g[0] not in comps[0])
        signs=[]
        for j,c in enumerate(comps):
            t=comps[j^swap]
            perm=[t.index(g[i]) for i in c]
            signs.append(round(np.linalg.det(np.eye(6)[perm])))
        hist[str((swap,*signs))]+=1
    axes=[tuple(np.flatnonzero((M[i]==0)&((M@M)[i]>0)))+(i,) for i in range(12)]
    axes=sorted(set(tuple(sorted(a)) for a in axes))
    axes_perm={tuple(axes.index(tuple(sorted(g[i] for i in a))) for a in axes) for g in groups}
    def product(g,h):return tuple(g[i] for i in h)
    def order(g):
        t=g;n=1
        while t!=tuple(range(len(g))):
            t=product(t,g);n+=1
        return n
    center=sum(all(product(g,h)==product(h,g) for h in groups) for g in groups)
    # Small generating set for independent GAP identification
    generators=[];seen={tuple(range(12))}
    for g in sorted(groups):
        if g not in seen:
            generators.append(g)
            todo=list(seen)
            while todo:
                a=todo.pop()
                for b in generators:
                    c=product(a,b)
                    assert c in groups
                    if c not in seen:seen.add(c);todo.append(c)
    return dict(center=center,orders=dict(Counter(map(order,groups))),axis_image=len(axes_perm),axis_orders=dict(Counter(map(order,axes_perm))),generators=[[int(i+1) for i in g] for g in generators],total=total,image=len(groups),kernel=groups[tuple(range(12))],swap_parity=dict(hist),first_component=list(map(int,comps[0])))
if __name__=='__main__':print(json.dumps(run(),indent=2))