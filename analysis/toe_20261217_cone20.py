import numpy as np
from scipy.linalg import null_space
from itertools import combinations
lines=[[0,12,22,29],[0,13,21,30],[0,15,25,32],[0,16,24,33],[1,12,20,27],[1,13,19,28],[1,17,25,38],[1,18,33,35],[2,10,22,28],[2,11,21,27],[2,16,26,38],[2,18,32,36],[3,10,20,30],[3,11,19,29],[3,15,26,35],[3,17,24,36],[4,15,23,27],[4,16,19,31],[4,17,22,34],[4,18,30,37],[5,10,25,31],[5,13,26,34],[5,14,24,27],[5,18,29,39],[6,10,23,33],[6,12,26,37],[6,14,19,32],[6,17,21,39],[7,11,25,37],[7,13,23,36],[7,14,22,35],[7,16,20,39],[8,11,33,34],[8,12,31,36],[8,14,30,38],[8,15,28,39],[9,20,32,34],[9,21,31,35],[9,23,29,38],[9,24,28,37]]
B=np.array([[int(i in c) for i in range(40)] for c in lines])
def extend(o,R):
    if len(o)==10:yield o
    for i in R:
        yield from extend(o+[i],[j for j in R if j>i and not adj[i,j]])
adj=B.T@B
O=list(extend([],list(range(40))))
N=null_space(B)
def gram(o):
    v=N.T@np.array([-3 if i in o else 1 for i in range(40)])
    D=null_space(N[o])
    return (np.outer(v,v)+48*D@D.T)/24
X=np.array(list(map(gram,O)))

P=8*np.eye(40,dtype=int)-4*(adj-4*np.eye(40,dtype=int))+1
F=np.rint(24*(N@X@N.T)).astype(np.int64)
assert len(O)==36 and not np.any(B@F)
assert np.all(F[:,adj==4]==9) and np.all(F[:,adj==1]==-3)
D=(F-P).reshape(36,-1)
assert not D.sum(0).any()
assert not np.any(D@D.T%576)
Y=D@D.T//576
assert np.array_equal(Y@Y,54*Y) and np.trace(Y)==20*54
assert np.array_equal(P@P,24*P) and np.trace(P)==15*24
def group():
    A=np.array([[len(set(a)&set(b))==4 for b in O] for a in O])
    refs=[]
    for i in range(36):
        v=A[:,A[i]]
        r=[]
        for j in range(36):
            same=np.where((v==v[j]).all(1))[0]
            r.append(same.sum()-j if len(same)==2 else j)
        assert sorted(r)==list(range(36))
        assert np.array_equal(Y[r][:,r],Y)
        refs.append(r)
    rows={bytes(range(36))}
    for r in refs:

        todo=list(rows)
        while todo:
            h=todo.pop()
            for b in refs[:refs.index(r)+1]:
                q=h.translate(bytes(b)+bytes(range(36,256)))
                if q not in rows:rows.add(q);todo.append(q)
        if len(rows)==51840:break
    return np.frombuffer(b"".join(sorted(rows)),dtype=np.uint8).reshape(-1,36)
def molien(g):
    c=np.ones((len(g),9),dtype=np.int64)
    t=[]

    h=g
    for j in range(1,9):
        assert not np.any(Y[h,np.arange(36)].sum(1)%54)
        t.append(Y[h,np.arange(36)].sum(1)//54)
        num=sum(t[i-1]*c[:,j-i] for i in range(1,j+1))
        assert not np.any(num%j)
        c[:,j]=num//j
        h=g[np.arange(len(g))[:,None],h]
    assert not np.any(c.sum(0)%len(g))
    return c.sum(0)//len(g)
if __name__=='__main__':
    g=group()
    print(g.shape,molien(g))

def verify(h,g,rank):
    assert len(np.unique(h,axis=0))==51840
    # All 40 site labels give distinct incidence masks.
    assert all(np.array_equal(np.sort(r),np.arange(40)) for r in h)
    for a in range(0,len(h),512):
        z=h[a:a+512]
        assert np.all(adj[z[:,:,None],z[:,None,:]]==adj)
    # F(o) is uniquely characterized by its collapsed face (earlier proof).
    # Also verify directly for a generating family by growing its closure.
    done={bytes(range(40))}
    tabs=[]
    for r in h.astype(np.uint8):
        key=r.tobytes()
        if key in done:continue
        lookup={tuple(o):i for i,o in enumerate(O)}
        for i,o in enumerate(O):
            j=lookup[tuple(sorted(r[o]))]
            assert np.array_equal(F[j][r][:,r],F[i])
        tabs.append(key+bytes(range(40,256)))
        todo=list(done)
        while todo:
            b=todo.pop()
            for tab in tabs:
                t=b.translate(tab)
                if t not in done:done.add(t);todo.append(t)
        if len(done)==51840:break
    assert len(done)==51840
    assert rank(B)==25 and rank(P)==15
    i,j=np.where(np.triu(adj))
    A=np.stack([P[i,a]*P[j,b]+P[j,a]*P[i,b] for a,b in combinations(range(40),2)],axis=1)
    assert rank(A)==100
