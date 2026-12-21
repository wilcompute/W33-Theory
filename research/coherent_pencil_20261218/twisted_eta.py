"""Flat charge conjugation backgrounds on a square torus cellulation."""
from itertools import product
from eta_flags import D,lines
from marked_peres import reduce_rows,words
import json
import numpy as np

def model(n,a,b,p=3):
    # Commuting covariant differences with seam transport -1 where specified.
    def diff(s):
        t=np.roll(np.eye(n,dtype=int),-1,axis=0)
        t[-1,0]=(-1)**s
        return t-np.eye(n,dtype=int)
    x,y=np.kron(diff(a),np.eye(n,dtype=int)),np.kron(np.eye(n,dtype=int),diff(b))
    star=np.vstack([x,y]).T
    face=np.hstack([-y,x])
    assert not (star@face.T).any()
    ids=[(i*n//4)*n+j*n//4 for i,j in D]
    def rank(m):
        if p==3:return len(reduce_rows(m))
        r=m%p
        i=0
        for col in range(r.shape[1]):
            nz=np.flatnonzero(r[i:,col])
            if len(nz):
                j=i+nz[0]
                r[[i,j]]=r[[j,i]]
                r[i]=r[i]*pow(int(r[i,col]),-1,p)%p
                v=r[:,col].copy()
                v[i]=0
                r=(r-v[:,None]*r[i])%p
                i+=1
        return i
    r=rank(star)
    k0=2*n*n-r-rank(face)
    k=2*n*n-r-rank(np.delete(face,ids,axis=0))
    assert (k0,k)==((0,12) if p!=2 and (a or b) else (2,13))
    if k0==0 and p==3:
        # Straight dual loops close up to sign. The accumulated mismatch is a unit.
        loops=[]
        for h in ids:
            i,j=divmod(h,n)
            path=[(n*((i+s)%n)+j if a else n*i+(j+s)%n) for s in range(n)]
            support=[v+(n*n if a else 0) for v in path]
            winding=np.zeros(2*n*n,dtype=int)
            for s,v in enumerate(support):
                winding[v]=(-1 if s==0 else (-1)**int((i if a else j)+s>=n))
            syndrome=face@winding%3
            assert np.flatnonzero(syndrome).tolist()==[h]
            loops.append(winding*syndrome[h]%3)
        assert np.array_equal(face@np.array(loops).T%3,np.eye(n*n,dtype=int)[:,ids])
    return dict(n=n,p=p,twist=[a,b],closed=k0,punctured=k)

def mark():
    out=[]
    for u in [(1,0),(0,1),(1,1)]:
        # character (a,b) is Poincare dual to the half point (b,a).
        pairs={tuple(sorted((i,D.index(tuple((x+2*v)%4 for x,v in zip(d,u))))))
               for i,d in enumerate(D)}
        labels={i:j for j,c in enumerate(sorted(pairs)) for i in c}
        support=[tuple(sorted(labels[i] for i in t)) for t in lines]
        assert len(set(support))==4 and all(support.count(t)==4 for t in support)
        out.append(dict(twist=u[::-1],pairs=sorted(pairs)))
    return out

def obstruct():
    t=np.array([[1,1,1,0],[0,1,-1,1]])
    forced=[]
    for s in product([1,-1],repeat=4):
        m=reduce_rows(np.vstack([np.ones(4,dtype=int),t*s]))
        v=words(len(m))@m%3
        one=v[(v!=0).sum(1)==1]
        assert len(one)==2
        forced.append(int(np.flatnonzero(one[0])[0]))
    return forced

if __name__=='__main__':
    print(json.dumps(dict(runs=[model(n,a,b,p) for n,p in [(8,3),(12,3),(8,2),(8,5)]
        for a,b in product(range(2),repeat=2)],pairings=mark(),forced=obstruct())))
