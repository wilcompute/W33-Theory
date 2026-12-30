"""Compare independent rank d input sets with the same contest rule."""
from contest import np,json,compete
from scipy.spatial import ConvexHull
from scipy.linalg import eigvalsh

def run(d):
    rng=np.random.default_rng(113+d)
    n=7*d
    X=rng.normal(size=(n,d)); X/=np.linalg.norm(X,axis=1)[:,None]
    G=X@X.T
    R=(1-G)/2
    H=ConvexHull(X)
    assert H.equations[:,-1].max()<0
    T=H.simplices
    pts=np.linalg.solve(X[T],np.ones((len(T),d,1)))[...,0]
    M=np.zeros((n,n)); V=[]
    for i in range(n):
        mask=(T==i).any(1)
        Y=pts[mask]-X[i]
        V.append(ConvexHull(Y@np.linalg.svd(X[i:i+1])[2][1:].T).volume)
        for j in np.unique(T[mask]):
            if j<=i:continue
            Z=pts[mask&(T==j).any(1)]
            coords=Z@np.linalg.svd(X[[i,j]])[2][2:].T
            area=ConvexHull(coords).volume if d>3 else np.ptp(coords)
            M[i,j]=M[j,i]=area/np.sqrt(1-G[i,j]**2)
    V=np.array(V)
    L=np.diag(M.sum(1))-M
    h=(R*M).sum(1)/M.sum(1)
    ev=eigvalsh(L,np.diag(M.sum(1)*h))
    E=2*M*R/((d-1)*V[:,None])
    p,ess=compete(R,0,1000000,99)
    err=abs(E.sum(1)-1).max()
    assert err<1e-8 and abs(ev[1:d+1]-2).max()<1e-7 and ev[d+1]>2+1e-6
    return dict(rank=d,sites=n,multiplicity=int((abs(ev-2)<1e-7).sum()),next=ev[d+1],
                partition=err,effective=float(ess),contest_tv=abs(p-E[0]).sum()/2)
if __name__=='__main__':print(json.dumps([run(d) for d in (3,4,5,6)],indent=2))
