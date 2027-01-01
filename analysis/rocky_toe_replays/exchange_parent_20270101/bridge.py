from turns import data
import numpy as np
from itertools import product,combinations

from collections import Counter


def symplectic():
    I=np.eye(4,dtype=int)
    J=np.vstack([I[2:],-I[:2]])
    pts=[np.array(v) for v in product(range(3),repeat=4) if v<tuple(-x%3 for x in v)]
    lines={}
    for i,j in combinations(range(40),2):
        a,b=pts[i],pts[j]
        if a@J@b%3:
            continue
        L=tuple(k for k,p in enumerate(pts) if (a@J@p)%3==(b@J@p)%3==0)
        lines[L]=np.array([a,b])
    assert len(lines)==40
    B=np.stack(list(lines.values()))
    X=B[:,None]@J@B.transpose(0,2,1)[None,:]
    D=(X[:,:,0,0]*X[:,:,1,1]-X[:,:,0,1]*X[:,:,1,0])%3
    return list(lines),np.where(D==2,-1,D)

def test():
    R,W,H,f,z=data()
    M=H[f==24]
    _,idx=np.unique((M@R.T%3==0),axis=0,return_index=True)
    M=M[idx]
    D=(M[:,None]-M[None,:])%3
    d=6+((D@R.T)%3==0).sum(2)
    S=(d==36).astype(int)-(d==30)
    lines,L=symplectic()
    assert np.trace(L@L@L)==-6480
    def match(pairs,src,dst):
        if not src:
            return [dict(pairs)[k] for k in range(40)]
        def buckets(nodes,A,side):
            b={}
            for i in nodes:
                key=tuple(abs(A[i,p[side]]) for p in pairs)
                b.setdefault(key,[]).append(i)
            return b
        a,b=buckets(src,S,0),buckets(dst,L,1)
        if {k:len(v) for k,v in a.items()}!={k:len(v) for k,v in b.items()}:
            return
        key=min(a,key=lambda k:len(a[k]))
        i=a[key][0]
        for j in b[key]:
            out=match(pairs+[(i,j)],src-{i},dst-{j})
            if out:
                return out
    order=match([],set(range(40)),set(range(40)))
    T=L[np.ix_(order,order)]

    U=T*S
    x=np.zeros(40,dtype=int)
    x[0]=1
    for _ in range(3):
        for u,v in zip(*np.nonzero(U)):
            if x[u]: x[v]=x[u]*U[u,v]
    assert np.array_equal(S,T*x[:,None]*x[None,:])
    assert np.array_equal(S@S,27*np.eye(40)-6*S)
    triangles=Counter(int(S[i,j]*S[j,k]*S[i,k]) for i,j,k in combinations(range(40),3))
    assert triangles[-1]==2160 and triangles[1]==1080
    sign=np.array([-1,1,-1,-1,1,-1,1,1,-1,1,1,1,-1,-1,-1,-1,-1,-1,-1,1,-1,1,1,1,-1,-1,-1,1,-1,-1,-1,-1,1,-1,1,1,-1,1,-1,1])
    assert np.array_equal(S@sign,3*sign)
    bad=(S*sign[:,None]*sign[None,:]==-1).astype(int)
    assert np.all(bad.sum(1)==12)
    # The mismatched graph of this witness is not strongly regular.
    hist=Counter(map(int,(bad@bad)[bad==1]))
    assert len(hist)>1
    # All 240 residues, including central lifts and inversions
    idx0=(M@R.T%3==0).astype(int)
    M0=H[f==24]
    rootmask=(M0@R.T%3==0).astype(int)
    types=rootmask@idx0.T
    assignment=np.argmax(types,axis=1)
    turns=M[assignment]
    o=np.where(np.all(((M0-turns)@R.T)%3==0,axis=1),1,-1)
    assert np.all(((M0-turns*o[:,None])@R.T)%3==0)
    assert np.all(np.ptp((M0-turns*o[:,None])@W.T%3,axis=1)==0)
    relative=6+(((M0[:,None]-M0[None,:])@R.T)%3==0).sum(2)
    expected=S[np.ix_(assignment,assignment)]*o[:,None]*o[None,:]
    assert np.array_equal((relative==36).astype(int)-(relative==30),expected)
    return dict(residues=M.tolist(),lines=[list(lines[i]) for i in order],switch=x.tolist(),
                conflicts=int(bad.sum()//2),witness=sign.tolist(),triangles=triangles,common_neighbors=hist)

if __name__=='__main__':
    test()
