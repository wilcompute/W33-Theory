"""Exact dark-channel theorem via observability on free fermion graphs."""
import sympy as sp
import numpy as np
from itertools import combinations,product
import json

def adj(n,edges):
    A=sp.zeros(n)
    for a,b in edges:A[a,b]=A[b,a]=1
    return A
def dark(A,ports):
    n=A.rows;B=sp.eye(n)[list(ports),:]
    O=B
    for k in range(1,n):
        B=B*A;O=O.col_join(B)
    W=sp.Matrix.hstack(*O.nullspace()) if O.rank()<n else sp.zeros(n,0)
    assert (sp.eye(n)[list(ports),:]*W)==sp.zeros(len(ports),W.cols)
    assert W.row_join(A*W).rank()==W.cols
    zero=sp.Matrix.vstack(A,sp.eye(n)[list(ports),:]);zero_dim=n-zero.rank()
    return dict(ports=list(ports),n=n,observable_rank=O.rank(),dark_dim=W.cols,zero_dark_dim=zero_dim,
        dark_fermionic_modes_32=32*W.cols,zero_dark_fermionic_modes_32=32*zero_dim)
def run():
    rows=[]
    for n in (7,8,9,12):
        A=adj(n,[(i,i+1) for i in range(n-1)])
        for ports in [(0,), (n//2,)]:
            rows.append(dict(graph='path',**dark(A,ports)))
        A=adj(n,[(i,(i+1)%n) for i in range(n)])
        for ports in [(0,),(0,1)]:
            rows.append(dict(graph='cycle',**dark(A,ports)))
    assert all(r['dark_dim']==0 for r in rows if r['graph']=='path' and r['ports']==[0])
    assert all(r['dark_dim']==0 for r in rows if r['graph']=='cycle' and r['ports']==[0,1])
    N=4;vs=list(product(range(N),repeat=2));ix={x:i for i,x in enumerate(vs)}
    A=adj(16,[(i,ix[((x+1)%N,y)]) for i,(x,y) in enumerate(vs)]+[(i,ix[(x,(y+1)%N)]) for i,(x,y) in enumerate(vs)])
    eigs=A.eigenvects();assert sorted((int(v),m) for v,m,_ in eigs)==[(-4,1),(-2,4),(0,6),(2,4),(4,1)]
    E=[sp.Matrix.hstack(*basis) for _,_,basis in eigs]
    # At least 6 ports needed by zero-eigenspace dimension. Search a
    # deterministic witness using modular rank, then exact rational test.
    Em=[np.array(e,dtype=int)%1009 for e in E]
    assert all(all(sp.Rational(x).q==1 for x in e) for e in E)
    def rank_mod(A):
        A=A.copy();r=0
        for j in range(A.shape[1]):
            inds=np.flatnonzero(A[r:,j])
            if not len(inds):continue
            i=r+int(inds[0]);A[[r,i]]=A[[i,r]];A[r]=A[r]*pow(int(A[r,j]),-1,1009)%1009
            for k in range(r+1,len(A)):A[k]=(A[k]-A[k,j]*A[r])%1009
            r+=1
        return r
    witness=None
    for ports in combinations(range(16),6):
        if all(rank_mod(e[list(ports)])==e.shape[1] for e in Em):
            witness=ports;break
    assert witness is not None
    assert all(e[list(witness),:].rank()==e.cols for e in E)
    w=dark(A,witness);assert w['dark_dim']==0
    return dict(rows=rows,torus=dict(spectrum=[(int(v),m) for v,m,_ in eigs],minimum_ports=6,witness_coordinates=[vs[i] for i in witness],**w),
        scope='for arbitrary interacting bath, free one-body F, coupling matrix B, dark subspace intersection ker(B F^k) is invariant and exactly factors; absence of dark modes not sufficient for interaction-induced gap')
if __name__=='__main__':print(json.dumps(run(),indent=2))
