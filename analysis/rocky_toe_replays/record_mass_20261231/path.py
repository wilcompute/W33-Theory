"""Finite common clock rescaling at fixed edges with a Newton correction."""
from spectral import np,json,solve,spectrum
def path(t,target):
    X,w,_=solve(t,np.zeros(720))
    ref=spectrum(X,w)[0]*target
    X,w,_=solve(t*np.sqrt(target),np.zeros(720))
    X0=X.copy()
    i,j=w.E.T
    def obs(Y):
        G=Y@Y.T
        return np.r_[G.diagonal()/2,G[i,j]]
    base=obs(X)
    errors=[]
    for n in range(6):
        om,J,W,P=spectrum(X,w)
        d=np.log(ref/om)
        errors.append(float(max(abs(d))))
        if errors[-1]<2e-10 or n==5:break
        X+=(W@np.linalg.solve(J,d)).reshape(120,8)
        for _ in range(8):
            delta=base-obs(X)
            if max(abs(delta))<1e-15:break
            X+=(P[:,:840]@delta).reshape(120,8)
    error=max(abs(base-obs(X)))
    assert error<1e-12 and errors[-1]<2e-10
    return dict(t=t,target=target,errors=errors,edge_error=error,change=np.linalg.norm(X-X0))
if __name__=='__main__':print(json.dumps([path(t,r) for t,r in ((.35,.99),(.035,.8),(.035,.5))],indent=2))
