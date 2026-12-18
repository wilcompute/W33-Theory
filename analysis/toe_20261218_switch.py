from toe_20261218_golay_bridge import *
from collections import deque,defaultdict
def key(x):return x.tobytes()
nodes={key(b):b for m,b in codes}
Y=list(nodes.values())
ds=[]
log=[]
for b0 in Y:
    l=comp(b0,kernel(b0))
    log.append(l)
    ds.append(int(((span(l)[1:,None]^span(b0)).sum(2)).min()))
edges={}
synd={}
def solve(A):
    # right generalized inverse in row convention
    n,m=A.shape
    Z=np.hstack([A,np.eye(n,dtype=int)])
    cols=[]
    for j in range(m):
        r=len(cols)
        ids=np.flatnonzero(Z[r:,j])
        if len(ids)==0:continue
        s=r+ids[0]
        Z[[r,s]]=Z[[s,r]]
        v=Z[:,j].copy();v[r]=0
        Z^=np.outer(v,Z[r]);cols.append(j)
    T=np.zeros((m,n),int)
    T[cols]=Z[:len(cols),m:]
    return T,len(cols)
for i,j in combinations(range(len(Y)),2):
    x,y=Y[i],Y[j]
    r= len(basis(x@y.T))
    if len(basis(np.vstack([x,y])))!=10+r:continue
    for s,t in [(i,j),(j,i)]:
        x,y=Y[s],Y[t]
        l=log[s]
        g=solve(x@y.T%2)[0]
        z=l^(l@y.T@g@x%2)
        assert not (z@y.T%2).any()
        V=np.vstack([log[t],y])
        M=(z@solve(V)[0])[:,:4]%2
        assert len(basis(M))==4 and len(basis(np.vstack([z^(M@log[t]%2),y])))==10
        edges[s,t]=M
        synd[s,t]=r
    assert np.array_equal(edges[i,j]@edges[j,i]%2,np.eye(4))
def components(sel):
 seen=set()
 for i in sel:
    if i in seen:continue
    q=[i];seen.add(i);T={i:np.eye(4,dtype=int)};gens={}
    for j in q:
        for k in sel:
            if (j,k) not in edges:continue
            x=T[j]@edges[j,k]%2
            if k not in seen:
                seen.add(k);q.append(k);T[k]=x
            m=x@solve(T[k])[0]%2
            gens[key(m)]=m
    A=[T[i]];S={key(T[i])}
    for u in A:
        for t in gens.values():
            x=u@t%2
            if key(x) not in S:S.add(key(x));A.append(x)
    yield (len(q),len(S))
for d in [2,4]:
 sel=[i for i,z in enumerate(ds) if z>=d]
 print(d,len(sel),Counter(r for (i,j),r in synd.items() if i in sel and j in sel),Counter(components(sel)))
out={}
for d in [2,4]:
    sel=[i for i,z in enumerate(ds) if z>=d]
    assert len(sel)==(48 if d==2 else 24)
    assert list(components(sel))==[(len(sel),1)]
    assert all((i,j) in edges for i,j in combinations(sel,2))
    out[d]=dict(nodes=len(sel),directed=dict(Counter(r for (i,j),r in synd.items() if i in sel and j in sel)),holonomy_order=1)
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
