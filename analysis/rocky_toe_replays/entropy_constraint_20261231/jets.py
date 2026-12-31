"""Modular third-order rank certificate."""
from patch_stress import lat
import numpy as np
from itertools import product,combinations_with_replacement
def rank(A,p=1000003,return_kernel=False):
    R=A.copy()%p
    piv=[]
    for j in range(R.shape[1]):
        r=len(piv)
        js=np.flatnonzero(R[r:,j])
        if not len(js):continue
        R[[r,r+js[0]]]=R[[r+js[0],r]]
        R[r]=R[r]*pow(int(R[r,j]),-1,p)%p
        col=R[:,j].copy()
        col[r]=0
        R=(R-col[:,None]*R[r])%p
        piv.append(j)
    if not return_kernel:return len(piv)
    free=sorted(set(range(R.shape[1]))-set(piv))
    Y=np.eye(R.shape[1],dtype=np.int64)[:,free]
    Y[piv,:]=-R[:len(piv),free]
    assert not np.any((A@Y)%p)
    return Y.T%p
def test():
    E=np.array(lat.E)
    V=list(product(range(4),repeat=3))
    links=[(i,j,V.index(tuple(v+e))) for i,v in enumerate(V) for j,e in enumerate(E) if max(v+e)<4]
    D=np.zeros((len(links),64,4),dtype=np.int64)
    W=np.zeros((len(links),7),dtype=np.int64)
    for a,(i,j,k) in enumerate(links):
        D[a,i,:3]=-E[j]
        D[a,k,:3]=E[j]
        D[a,[i,k],3]=sum(E[j])*(4-sum(E[j]))
        W[a,j]=1
    P=1000003
    Z=rank(D.reshape(len(links),-1).T,return_kernel=True)
    assert len(Z)==33
    mid=np.array([np.array(V[i])+V[k] for i,j,k in links])
    offs=np.array([(-1)**(sum(e)+1) for e in E])
    base=Z@W@offs%P
    ref=np.flatnonzero(base)[0]
    results=[]
    for n in range(4):
        terms=[]
        for indices in combinations_with_replacement(range(3),n):
            # Leibniz rule for each indexed derivative, phases use twice midpoint.
            Y=np.zeros((len(Z),7),dtype=np.int64)
            for mask in product(range(2),repeat=n):
                f,g=[Z@(W*np.prod(mid[:,[j for j,b in zip(indices,mask) if b==bit]],axis=1)[:,None])%P for bit in (0,1)]
                a=(g@offs)%P
                Y=(Y+f*a[ref]-a[:,None]*f[ref])%P
            terms.append(Y)
        results.append(rank(np.hstack(terms)))
    assert results==[0,0,0,5]
    return dict(kernel=len(Z),modulus=P,ranks=results)
if __name__=='__main__':print(test())
