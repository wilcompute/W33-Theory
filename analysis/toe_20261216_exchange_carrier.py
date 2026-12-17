"""Binary exchange carriers and the Euclidean lift obstruction."""
import numpy as np
import json
from pathlib import Path

def run():
    results={}
    for m in [4,6,8,10]:
        r=2**(m//2-1)
        x=np.arange(1<<m)
        q=sum(((x>>i)&3)==3 for i in range(0,m,2))%2
        V=x[q==1]
        n=len(V)
        H=1-2*q[V[:,None]^V[None,:]]
        I=np.eye(n,dtype=int)
        assert np.array_equal(H@H,2*r*r*I-r*H)
        assert n==r*(2*r-1)
        assert np.all(np.bincount((V[:,None]^V[None,:]).ravel())[1:]==r*(r-1))
        A=np.column_stack([np.ones(n,int),(V[:,None]>>np.arange(m))&1])
        tri=not np.any(np.einsum('ia,ib,ic->abc',A,A,A)%2)
        assert tri==(m>=6)
        results[m]=dict(n=n,bound=4+6*r,triorthogonal=tri,min_projected=4-r)
        if m==6:
            K=4*I-H
            assert np.array_equal(K@K,12*K)
            assert K.trace()==84
            # Fix one orientation by making all overlaps with site 0 positive.
            signs=np.where(K[0]>0,1,-1)
            G=(K*signs[:,None]*signs[None,:]+1)//2
            G=np.vstack([np.ones(29,int),np.column_stack([np.ones(28,int),G])])
            G[0,0]=2
            pool=set(map(tuple,G))
            todo=list(pool)
            while todo:
                a=np.array(todo.pop())
                for i in np.flatnonzero(a):
                    b=tuple(a-a[i]*G[i])
                    if b not in pool:
                        pool.add(b)
                        todo.append(b)
            assert len(pool)==240
            results[m].update(roots=len(pool),projected_rank=7)
    return results

if __name__=='__main__':
    data=run()
    print(data)
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
