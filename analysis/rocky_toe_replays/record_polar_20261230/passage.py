"""Recover a scalar field by counting failures along a walk to a random target."""
from anomaly import projectors
from records import np,json,sphere,decode

def passage(P,h):
    # Fundamental matrix from probabilities, no clock, norm or lengths
    n=len(h)
    R=np.eye(n)-P
    mu=np.linalg.solve(R.T+np.ones_like(P)/n,np.ones(n)/n)
    pi=mu*h/(mu@h)
    Z=np.linalg.inv(R/h[:,None]+pi[None,:])
    T=(Z.diagonal()[None,:]-Z)/pi[None,:]
    err=abs((R@T-h[:,None])[~np.eye(n,dtype=bool)]).max()
    assert err<1e-8 and T.min()>-1e-9
    return T,pi,err

def trial(n):
    X,_=sphere(n,1)
    R=projectors(np.c_[X,np.zeros(n)])
    w,M,V=decode(R)
    P=M/M.sum(1)[:,None]
    h=(P*R).sum(1)
    T,pi,err=passage(P,h)
    U=np.c_[X,np.zeros(n)];U[0,:4]*=np.cos(.01);U[0,4]=np.sin(.01)
    delta=(P*(projectors(U)-R)).sum(1)
    target=pi*delta/h
    assert target.min()>-1e-12
    target=target/target.sum()
    S=T@target
    field=(pi@S-S)/(1.5*V.sum())
    L=np.diag(M.sum(1))-M
    b=target-V/V.sum()
    residual=abs(L@field-b).max()
    stationary=abs(pi-V/V.sum()).max()
    killed=np.linalg.solve((np.eye(n)-P)[1:,1:],h[1:])
    killed_error=abs(killed-T[1:,0]).max()
    assert max(residual,stationary,killed_error)<1e-7
    # A direct Monte Carlo check, including the last arrival attempt
    result=dict(n=n,recursion=err,flux=residual,stationary=stationary,killed=killed_error)
    if n==60:
        rng=np.random.default_rng(192)
        pos=np.ones(30000,dtype=int)
        cost=np.zeros(len(pos))
        cdf=P.cumsum(1);cdf[:,-1]=1
        while np.any(pos):
            k=np.flatnonzero(pos)
            i=pos[k]
            j=(cdf[i]<rng.random((len(k),1))).sum(1)
            cost[k]+=rng.random(len(k))<R[i,j]
            pos[k]=j
        result.update(mean=cost.mean(),expected=T[1,0],standard_error=cost.std()/np.sqrt(len(cost)))
    return result
if __name__=='__main__':print(json.dumps([trial(n) for n in (24,60,100,200,400,800)],indent=2))
