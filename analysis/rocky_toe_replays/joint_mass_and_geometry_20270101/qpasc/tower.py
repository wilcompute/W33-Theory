"""General rank-two hinge becomes a rank-m Pascal / spatial chart theorem."""
import json
from pathlib import Path
from math import prod
from qpasc import gb
import numpy as np
def qi(q,x):return (q**x-1)//(q-1)
def calc(q,m):
    n=2*m
    O=[(k,r) for k in range(n+1) for r in range(max(0,k-m),min(k,m)+1)]
    counts={o:q**((m-o[1])*(o[0]-o[1]))*gb(q,m,o[1])*gb(q,m,o[0]-o[1]) for o in O}
    sz=len(O); M=[[0]*sz for _ in O]; N=[[0]*sz for _ in O]; pos={o:i for i,o in enumerate(O)}
    for i,(k,r) in enumerate(O):
        if k==n:continue
        for rr,u in ((r+1,qi(q,m-r)),(r,qi(q,n-k)-qi(q,m-r))):
            if not u:continue
            j=pos[k+1,rr];M[j][i]=u
            c,rem=divmod(counts[k,r]*u,counts[k+1,rr]);assert rem==0
            N[i][j]=c
    A=np.array(M,dtype=object);B=np.array(N,dtype=object)
    diag=np.diag([qi(q,n-k)-qi(q,k) for k,r in O]).astype(object)
    assert np.array_equal(B@A-A@B,diag)
    # Count and exact recursion independent of huge raw subspace lattice
    assert sz==(m+1)**2
    chains=[]
    for r in range(m+1):
        a=[q**r*qi(q,i+1)*qi(q,n-2*r-i) for i in range(n-2*r)]
        assert a==np.cumsum([qi(q,n-k)-qi(q,k) for k in range(r,n-r)],dtype=object).tolist()
        chains.append(dict(length=n-2*r+1,product_squared=str(prod(a)),weights_squared=a))
    # rank-one symmetric elementary coordinate span (integer lattice, upper triangle coords)
    ix=[(i,j) for i in range(m) for j in range(i,m)]
    vecs=[np.eye(m,dtype=int)[i] for i in range(m)]
    vecs += [np.eye(m,dtype=int)[i]+np.eye(m,dtype=int)[j] for i in range(m) for j in range(i+1,m)]
    X=np.array([[u[i]*u[j] for i,j in ix] for u in vecs],dtype=int)
    assert abs(round(np.linalg.det(X)))==1
    return dict(q=q,lagrangian_rank=m,family_chains=m+1,spatial_rank=len(ix),selected_dimension=sz,chart_size=str(q**len(ix)),raw_dimension=str(sum(counts.values())),chains=chains)
def main():
    ans=[calc(q,m) for q in (2,3,5,7) for m in range(1,7)]
    Path(__file__).with_suffix('.json').write_text(json.dumps(ans,indent=2)+'\n')
    print('24 exact orbit commutators and rank-one integer span checks passed')
if __name__=='__main__':main()
