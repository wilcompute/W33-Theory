"""Clock elimination and quadratic hidden record response."""
from contest import np,json
from dual import model
from scipy.linalg import eigh,null_space

def trial(n,seed):
    if seed==0:
        from records import World,ConvexHull
        t=2*np.pi*np.arange(n)/n
        X=np.c_[np.cos(t),np.sin(t),np.cos(2*t),np.sin(2*t)]/np.sqrt(2)
        w=World(ConvexHull(X).simplices,n)
        i,j=w.E.T
        l=np.arccos((X[i]*X[j]).sum(1))
        H=w.second(l); H=(H+H.T)/2
        P=(np.eye(n)[i]+np.eye(n)[j])*np.tan(l[:,None]/2)
        assert w.m==n*(n-1)//2
    else:X,w,l,H,P=model(n,seed)
    A=H@P
    C=P.T@A
    K=H-A@np.linalg.pinv(C,hermitian=True,rcond=1e-10)@A.T
    K=(K+K.T)/2
    d=w.m-4*n+10
    vals,Z=eigh(K)
    assert (vals<-1e-7).sum()==d and vals.max()<1e-7
    Z=Z[:,:d]
    i,j=w.E.T
    # Each symmetric form produces one wave coordinate
    F=np.zeros((d,n,n))
    a=Z.T/(2*np.sin(l))
    F[:,i,j]=-a; F[:,j,i]=-a
    diag=np.arange(n)
    F[:,diag,diag]=-np.einsum('aij,ij->ai',F,X@X.T)
    constraint=abs(F@np.c_[np.ones(n),X]).max()
    assert constraint<1e-7
    B=null_space(np.c_[np.ones(n),X].T)
    M=(B.T@F@B).reshape(d,-1)
    # Project the identity onto the silent subspace, then alternate
    # between the affine null condition and spectra above 0.02
    T=np.eye(n-5)
    Q=np.linalg.qr(M.T,mode='reduced')[0]
    # Douglas-Rachford for subspace and matrices above identity.
    # A positive dual witness blocks any strictly positive silent matrix.
    x=T.copy()
    for k in range(1500):
        stress=(Q@(Q.T@x.ravel())).reshape(T.shape)
        T=x-stress
        ev=eigh(T,eigvals_only=True)
        es=eigh(stress,eigvals_only=True)
        if ev.min()>1e-6 or es.min()>1e-6:break
        val,U=eigh(2*T-x)
        x+= (U*np.maximum(val,1))@U.T-T
    dual_ratio=float(es.min()/max(1,es.max()))
    # Explicit signed wave target, then shift by the silent covariance
    target=np.sin(np.arange(d)+.7)
    D=(M.T@np.linalg.solve(M@M.T,target)).reshape(T.shape)
    shift=None
    if ev.min()>1e-6:
        shift=float(1+max(0,-eigh(D,T,eigvals_only=True).min()))
        D+=shift*T
        assert np.linalg.eigvalsh(D).min()>0
    err=abs(M@D.ravel()-target).max()
    assert err<1e-6
    h=np.random.default_rng(seed).normal(size=n)
    delta=(np.cos(l)*(h[i]**2+h[j]**2)/2-h[i]*h[j])/np.sin(l)
    predicted=K@delta
    def wave(e):
        Y=np.c_[X*np.cos(e*h[:,None]),np.sin(e*h)]
        angles=np.arccos((Y[i]*Y[j]).sum(1))
        return np.linalg.norm(K@(angles-l)/e**2-predicted)/np.linalg.norm(predicted)
    return dict(n=n,seed=seed,modes=d,constraint=constraint,iterations=k+1,
        dual_ratio=dual_ratio,stress_min=float(es.min()),silent_min=float(ev.min()),shift=shift,error=err,check_angles=[wave(.002),wave(.001)])
if __name__=='__main__':print(json.dumps([trial(n,0) for n in (6,9,12)]+[trial(n,1) for n in (12,18,24,40,60,100,120)],indent=2))
