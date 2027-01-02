import itertools as it,json,numpy as np
from pathlib import Path
p=Path(__file__).resolve().parent
from scipy.sparse import csr_matrix,identity,kron
from math import prod
N=3**6
I=np.arange(N).reshape((3,)*6)
def swap(i,j):
    return csr_matrix((np.ones(N),(np.arange(N),I.swapaxes(i,j).ravel())),shape=(N,N))
S={(i,j):swap(i,j) for i,j in it.combinations(range(6),2)}
H=sum(S.values())+3*identity(N)
def sign(q):return prod(1 if i<j else -1 for i,j in it.combinations(q,2))
def kernel():
    vec=[]
    for a in it.combinations(range(6),3):
        b=sorted(set(range(6))-set(a))
        v=np.zeros(N)
        for x,y in it.product(it.permutations(range(3)),repeat=2):
            d=np.zeros(6,int);d[list(a)]=x;d[b]=y
            v[I[tuple(d)]]=sign(x)*sign(y)
        vec.append(v)
    u,d,_=np.linalg.svd(np.array(vec).T,full_matrices=False)
    return u[:,d>1e-7]
U=kernel()
D,V=np.linalg.eigh(U.T@(S[4,5]@U))
B=U@V[:,D>0]
_,O=np.linalg.eigh(B.T@(S[0,1]@B))
B=B@O[:,::-1]
X=np.array([[0,1],[1,0]]);Z=np.diag([1,-1]);Y=1j*X@Z
def proj(i,j):return B.T@(S[i,j]@B)
if __name__=='__main__':
    spectrum,mult=np.unique(np.round(np.linalg.eigvalsh(H.toarray()),8),return_counts=True)
    assert B.shape==(729,2) and U.shape==(729,5) and mult[0]==5
    assert np.allclose(H@B,0) and np.allclose(S[4,5]@B,B)
    K=sum(np.kron(proj(*q),proj(*q)) for q in it.combinations(range(4),2))
    assert np.allclose(K,3*(np.kron(X,X)+np.kron(Z,Z)))
    # Exchange matching sites between the two cells, center by singlet expectation.
    def hop(v,i):
        return v.reshape((3,)*12).swapaxes(i,i+6).reshape(N,N)-v/3
    # one-address transfer and four-address sum
    count=np.array([np.bincount(x,minlength=3) for x in it.product(range(3),repeat=6)])
    root=(np.sort(count)==[1,2,3]).all(1)
    checks=[]
    for width in (1,4):
        F=[]
        for u,v in it.product(B.T,repeat=2):
            y=sum(hop(np.outer(u,v),i) for i in range(width))
            assert np.allclose(H@y,3*y) and np.allclose(H@y.T,3*y.T)
            F.append(y.ravel())
        F=np.array(F)
        G=F@F.T
        Gc=F.reshape(4,N,N)[:,root].reshape(4,-1)
        assert np.allclose(Gc@Gc.T,.75*G)
        if width==4:
            assert np.allclose(G, (32/9+1/6)*np.eye(4)+K/4)
        checks.append(dict(width=width,gram=G.round(10).tolist()))
    print(spectrum,mult,checks)
    (p/'cell.json').write_text(json.dumps(dict(spectrum=spectrum.tolist(),mult=mult.tolist(),checks=checks),indent=1)+'\n')
