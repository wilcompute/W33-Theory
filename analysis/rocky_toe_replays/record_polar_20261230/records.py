"""Decode the polar from comparisons, and comparisons from exchange intensities."""
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'chord_exchange_20261230'))
from dual import np,sphere,World,polar,ConvexHull
from scipy.linalg import eigh
from itertools import combinations

def faces(G):
    # exhaustive for small data. A factorization is faster at large n.
    if len(G)>26:
        s,U=eigh(G,subset_by_index=[len(G)-4,len(G)-1])
        hull=ConvexHull(U*np.sqrt(s))
        assert hull.equations[:,-1].max()<0
        return hull.simplices
    out=[]
    for ids in combinations(range(len(G)),4):
        try:v=np.linalg.solve(G[np.ix_(ids,ids)],np.ones(4))
        except np.linalg.LinAlgError:continue
        if (G[:,ids]@v).max()<1+1e-9:out.append(ids)
    return np.array(out)

def decode(R):
    G=1-2*R
    assert np.allclose(G,G.T) and np.allclose(G.diagonal(),1)
    assert np.linalg.matrix_rank(G,tol=1e-8)==4 and np.linalg.eigvalsh(G)[0]>-1e-9
    w=World(faces(G),len(G))
    T=w.T
    a=np.linalg.solve(G[T[:,:,None],T[:,None,:]],np.ones((len(T),4,1)))[:,:,0]
    M=np.zeros_like(G)
    stars=[[] for _ in w.E]
    for k,row in enumerate(w.id):
        for e in row:stars[e].append(k)
    for (i,j),ids in zip(w.E,stars):
        t=T[ids]
        # Gram matrix of polar vertices touching this edge, using only records
        B=np.einsum('ik,ikjl,jl->ij',a[ids],G[t[:,:,None,None],t[None,None,:,:]],a[ids])
        D=B-B.mean(0)-B.mean(1)[:,None]+B.mean()
        s,U=eigh(D)
        assert s[-2]>0 and abs(s[-3])<1e-7
        area=ConvexHull(U[:,-2:]*np.sqrt(s[-2:])).volume
        M[i,j]=M[j,i]=area/np.sqrt(1-G[i,j]**2)
    V=2*(M*R).sum(1)/3
    assert np.all(V>0)
    return w,M,V

def inverse(Q):
    # Right eigenfunctions of the negative generator at its first positive level
    L=np.diag(Q.sum(1))-Q
    s=np.linalg.eigvals(L)
    order=np.argsort(s.real)
    # real orthonormal basis even for complex conjugate eigenpairs
    Y=np.linalg.svd(L-s[order[1:5]].real.mean()*np.eye(len(L)))[2][-4:].T
    A=np.array([Y[:,i]*Y[:,j]*(1 if i==j else 2)
                for i in range(4) for j in range(i,4)]).T
    b,_,rank,_=np.linalg.lstsq(A,np.ones(len(Q)),rcond=1e-10)
    H=np.zeros((4,4));H[np.triu_indices(4)]=b
    H=H+np.triu(H,1).T
    assert rank==10 and np.linalg.eigvalsh(H).min()>0
    return Y@H@Y.T,s[order[1:6]].real.tolist()
def trial(n,seed=1):
    if n==120:
        from dual import model
        X,world,*_=model(n,seed); T=world.T
    else:X,T=sphere(n,seed)
    R=(1-X@X.T)/2
    w,M,V=decode(R)
    assert set(map(tuple,w.T))==set(map(tuple,np.sort(T,1)))
    i,j=w.E.T
    l=np.arccos(1-2*R[i,j])
    L=np.diag(M.sum(1))-M
    W=3*np.diag(V)-L
    Q=M/V[:,None]
    Y,e=inverse(7.3*Q)
    err=dict(polar=float(abs(W-polar(X,w,l)).max()),roundtrip=float(abs(Y-X@X.T).max()),
             failure_rate=float(abs((Q*R).sum(1)-1.5).max()))
    assert max(err.values())<1e-7
    # point load minus uniform density, solution of L f = b, zero volume mean
    b=np.eye(n)[0]-V/V.sum()
    f=np.linalg.solve(L+np.outer(V,V)/V.sum(),b)
    chi=np.arccos(np.clip(X@X[0],-1,1))[1:]
    pred=(np.pi-chi)/np.tan(chi)/(4*np.pi**2)
    pred-=V[1:]@pred/V[1:].sum()
    val=f[1:]-V[1:]@f[1:]/V[1:].sum()
    # A fixed source on compact space must have zero net load
    return dict(n=n,seed=seed,edges=w.m,errors=err,spectrum_scaled=e,
                attempt_rate_range=[Q.sum(1).min(),Q.sum(1).max()],
                green_relative_rms=np.linalg.norm(val-pred)/np.linalg.norm(pred),
                flux_error=abs(L@f-b).max(),volume=V.sum())
if __name__=='__main__': print(json.dumps([trial(n) for n in (12,24,60,100,120,200,400,800)],indent=2))
