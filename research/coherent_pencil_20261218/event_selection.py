"""Exact component test and a linearized symmetric-tensor countercheck."""
import numpy as np,json
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from marked_peres import words
from collections import Counter

def graph(n):
    x=words(n)
    d=(np.roll(x,-1,1)-x)%3
    k=3*((np.roll(x,1,1)-x)*d%3)+(np.roll(x,-2,1)-x)*d%3
    v,i=np.where(np.isin(k,[1,6,7]))
    y=x[v].copy()
    for j in (i,(i+1)%n):y[np.arange(len(v)),j]-=d[v,i]
    w=(y%3)@3**np.arange(n-1,-1,-1)
    A=coo_matrix((np.ones(len(v)),(v,w)),shape=(len(x),len(x))).tocsr()
    c,h=connected_components(A,directed=False)
    deg=(np.bincount(v,minlength=len(x))==1)&(np.bincount(w,minlength=len(x))==1)
    valid=np.bincount(h[~deg],minlength=c)==0
    sizes=np.bincount(h)
    f=np.isin(k,[1,6,7])
    b=np.isin(k,[5,1,2])
    kept=sizes>1
    results=[]
    for r in range(1,1+n//2):
        conflict=(f&np.roll(f,r,1))|(b&np.roll(b,r,1))
        kept[h[conflict.any(1)]]=False
        results.append(int(kept.sum()))
    assert np.array_equal(kept,valid)
    windows=[]
    live=np.ones(c,dtype=bool)
    code=np.zeros(len(x),dtype=int)
    for width in range(1,n+1):
        code=3*code+x[:,width-1]
        if not valid.any():break
        allowed=np.unique(code[valid[h]])
        # Include every translate of a window, also for non-translation-fixed components.
        for j in range(n):
            labels=np.roll(x,-j,1)[:,:width]@3**np.arange(width-1,-1,-1)
            live[h[~np.isin(labels,allowed)]]=False
        windows.append([width,len(allowed),int(live.sum()),int(sum(live&(sizes==1)))])
        if np.array_equal(live,valid):break
    return dict(windows=windows,penalty=results,n=n,nullity=c,frozen=int(sum(sizes==1)),largest=int(max(sizes)),
        cycles=dict(Counter(map(int,sizes[valid]))))
if __name__=='__main__':print(json.dumps([graph(n) for n in range(6,13)]))
