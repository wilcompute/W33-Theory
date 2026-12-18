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
    # Pair syzygies of the scalar check. Generate shifts without inversion.
    xgen=[H]
    for i,j in pairs6:
        Y=np.zeros((6*n,n),dtype=int)
        Y[i*n:(i+1)*n]=Z[:,j*n:(j+1)*n]
        Y[j*n:(j+1)*n]=-Z[:,i*n:(i+1)*n]
        xgen.append(Y.T%p)
    GX=np.vstack(xgen)%p
    GZ=np.vstack([Z,full])%p
    assert not np.any(GX@Z.T%p)
    assert not np.any(H@GZ.T%p)
    # Compute smaller row bases for the symplectic rank.
    def independent(A):
        D={}
        for x in A:
            v=x.copy()
            while np.any(v):
                k=np.flatnonzero(v)[0]
                if k not in D:
                    D[k]=v*pow(int(v[k]),-1,p)%p
                    break
                v=(v-v[k]*D[k])%p
        return np.stack(list(D.values()))
    X=independent(GX)
    Y=independent(GZ)
    gauge=rank(X@Y.T,p)
    k=6*n-len(X)-len(Y)+gauge
    if L%p:
        assert k==6 and gauge==2*(n-1)
        assert len(X)-gauge==rx and len(Y)-gauge==rz
        U=np.kron(np.eye(6,dtype=int),np.ones((1,n),int))
        assert not np.any(U@X.T%p) and not np.any(U@Y.T%p)
        assert rank(U@U.T,p)==6
    # Scalar and vector dipoles when p divides L: affine test functions.
    coord=np.indices((L,)*3).reshape(3,n)
    if L%p==0:assert not np.any(coord@Z%p)
    return dict(L=L,p=p,N=6*n,X=len(X),Z=len(Y),gauge=gauge,logical=k,
                centerX=len(X)-gauge,centerZ=len(Y)-gauge,
                newX=len(X)-gauge-rx,newZ=len(Y)-gauge-rz)
if __name__=='__main__':
    rows=[]
    pairs6=[(a,b) for a in range(6) for b in range(a+1,6)]
    for L,p in [(2,3),(3,5),(3,3),(4,3),(5,5),(5,3)]:
        rows.append(test(L,p))
        print(rows[-1],flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(rows,indent=2)+'\n')
