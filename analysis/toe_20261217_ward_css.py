"""Odd-prime cyclic stabilizer shadow of the local tensor constraints."""
import numpy as np
from itertools import product,combinations_with_replacement
from pathlib import Path
import json
T=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
pairs=list(combinations_with_replacement(range(3),2))
def rank(A,p):
    A=A.copy()%p
    r=0
    for j in range(A.shape[1]):
        ids=np.flatnonzero(A[r:,j])
        if not len(ids):continue
        k=r+ids[0]
        A[[r,k]]=A[[k,r]]
        A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        rows=np.flatnonzero(A[:,j])
        rows=rows[rows!=r]
        A[rows]=(A[rows]-A[rows,j,None]*A[r])%p
        r+=1
    return r

def test(L,p):
    n=L**3
    I=np.eye(n,dtype=int)
    z=[I]+[np.roll(I.reshape(L,L,L,n),1,a).reshape(n,n) for a in range(3)]
    a=sum(z)
    d=[sum(t[i]*x for t,x in zip(T,z)) for i in range(3)]
    s=16*I-a@a.T
    C=np.vstack([s@sum(t[i]*t[j]*x for t,x in zip(T,z))+a.T@d[i]@d[j] for i,j in pairs])
    # coordinates are h_ij, dual p is doubled off diagonal
    H=np.hstack([np.vstack([int(i==r)*d[j].T+int(j==r)*d[i].T for r in range(3)]) for i,j in pairs])
    Z=C.T*np.repeat([1+int(i!=j) for i,j in pairs],n)
    assert not (H@Z.T).any()
    rx,rz=rank(H,p),rank(Z,p)
    print(L,p,rx,rz)
    if L%p:assert rx==3*n-3
    if L%p:assert rz==n-1
    # Spatially compact divergence-free tensor p_ij=v_i v_j
    # Choose v with sum d_i^* v_i=0 by rotating a fixed difference covector
    v=[d[1].T,-d[0].T,np.zeros_like(I)]
    W=np.vstack([(1+int(i!=j))*v[i]@v[j] for i,j in pairs])%p
    assert not (H@W%p).any()
    assert rank(np.vstack([Z,W.T[:1]]),p)>rz
    # Additional independent logical p's from the three axial curls.
    axes=[];vec=[]
    for a0 in range(3):
        B=np.eye(3,dtype=int)
        vv=[B[(a0+1)%3,i]*d[(a0+2)%3].T-B[(a0+2)%3,i]*d[(a0+1)%3].T for i in range(3)]
        vec.append(vv)
        axes.append(np.vstack([(1+int(i!=j))*vv[i]@vv[j] for i,j in pairs]).T)
    r=rank(np.vstack([Z,*axes]),p)-rz
    assert 6*n-rx-rz==2*n+(10 if L%p==0 else 4)
    mixed=[]
    for a0,b0 in [(0,1),(1,2),(2,0)]:
        v,u=vec[a0],vec[b0]
        mixed.append(np.vstack([(1+int(i!=j))*(v[i]@u[j]+u[i]@v[j]) for i,j in pairs]).T)
    full=np.vstack([*axes,*mixed])%p
    assert not (H@full.T%p).any()
    r0=rank(full,p)
    rk=rank(np.vstack([Z,full]),p)
    print("curl",6*n-rx-rk,rk-r0,flush=True)
    return dict(completed_k=6*n-rx-rk,extra= rk-r0,L=L,p=p,length=6*n,k=6*n-rx-rz,rankX=rx,rankZ=rz,
                local_weight=int(np.count_nonzero(W[:,0])),curl_logicals=r)
if __name__=='__main__':
    rows=[test(L,p) for L,p in [(2,3),(3,3),(3,5),(4,3),(5,5),(5,3)]]
    print(rows)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
