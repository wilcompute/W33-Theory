"""Enumerate graph automorphisms as signed permutations of sparse spectral axes."""
from graph_flavor import *
def linear(masks):
    piv={}
    for k,m in enumerate(masks):
        x=m;r=1<<k
        while x:
            j=x.bit_length()-1
            if j not in piv:
                piv[j]=(x,r);break
            a,b=piv[j];x^=a;r^=b
        if not x:yield None,r
    for j in sorted(piv):yield j,piv[j]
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
    v=B[0][:2];targets=set();orient=set();ok=0;raw=0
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
                p.update(q);raw+=1
                rhs=0
                for k,(h,i,j) in enumerate(eqs):
                    r=D[hp[h],p[i],p[j]]
                    if not r:break
                    if r!=D[h,i,j]:rhs|=1<<k
                else:
                    if any((rhs&r).bit_count()%2 for j,r in red if j is None):continue
                    z=0
                    for j,row in red:
                        if j is None:continue
                        m,r=row;z|=(((m&z).bit_count()+(rhs&r).bit_count())%2)<<j
                    perm=list(hp)+[4+p[i] for i in range(16)]
                    signs=np.array([1-2*((z>>j)&1) for j in range(20)])
                    target=tuple(sorted([int(p[i]) for i in v]))
                    W=np.empty_like(X);W[:,perm]=X*signs
                    assert set(map(tuple,W))==vertices
                    # Inner products determine adjacency.
                    assert np.array_equal(X@X.T==1,A.astype(bool))
                    targets.add(target);ok+=1
                    orient.add((target,int(np.sign(p[v[1]]-p[v[0]])*signs[4+v[0]]*signs[4+v[1]])))
    return dict(candidates=raw,permutations=ok,free_signs=dim,order=ok*2**dim,axis_pair_orbit=len(targets),oriented_witnesses=len(orient))
if __name__=='__main__':print(json.dumps(run(),indent=2))
