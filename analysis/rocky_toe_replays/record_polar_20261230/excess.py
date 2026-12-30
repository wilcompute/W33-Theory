"""Accumulate extra failures under native partial SWAP, remove a shared drift."""
from records import np,json,sphere,decode
from passage import passage

def check(n):
    X,_=sphere(n,1)
    R=(1-X@X.T)/2
    w,M,V=decode(R)
    P=M/M.sum(1)[:,None]
    h=(P*R).sum(1)
    b=np.argmin(X@X[0])
    delta=np.zeros(n); delta[0]=.2*P[0]@(R[b]-R[0])
    # Use reference failures to set the local attempt rate
    rate=h.min()/h
    f=np.zeros(n); raw=f.copy()
    T,pi,_=passage(P,h)
    charge=M[0].sum()*delta[0]
    target=charge*(pi@T[:,0]-T[:,0])/(1.5*V.sum())
    errors={}
    for k in range(1,2001):
        f=f+rate*(delta+P@f-f)
        raw=delta+P@raw
        if k in (1,10,50,200,500,2000):
            errors[k]=np.linalg.norm(f-pi@f-target)/np.linalg.norm(target)
    assert errors[2000]<1e-8
    return dict(uncalibrated_error=np.linalg.norm(raw-pi@raw-target)/np.linalg.norm(target),n=n,charge=charge,delta=delta[0],relative_errors=errors)
if __name__=='__main__':print(json.dumps([check(n) for n in (24,60,100,200,400)],indent=2))
