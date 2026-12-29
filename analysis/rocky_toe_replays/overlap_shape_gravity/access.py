"""Check discrete exchange currents by direct probability derivatives and test hidden phase."""
from overlap import evolve,shift,dot
import numpy as np,json

def experiment():
    n=96
    h,dt,X,*_=evolve(n)
    generators=np.array([[[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,-1],[0,1,0]]],float)
    def current(x,y):
        return np.stack([dot(x@A.T,y)/(1+dot(x,y)) for A in generators])
    err=0
    for i in range(1,len(X)-1):
        t=1+i*dt
        x=X[i]
        time=(t+dt/2)*current(x,X[i+1])+(t-dt/2)*current(x,X[i-1])
        space=t*(dt/h)**2*(current(x,shift(x,1))+current(x,shift(x,-1)))
        err=max(err,float(abs(time-space).max()))
    # Independent variation of Gaussian overlap evaluated from 2x2 determinants.
    x,y=X[3],shift(X[3],1)
    def matrix(x):
        u,v,w=x.T
        return np.array([[u+v,w],[w,u-v]]).transpose(2,0,1)
    eps=1.e-5
    discrepancy=[]
    for A,c in zip(generators,current(x,y)):
        def loss(d):
            B=matrix(x+d*x@A.T)
            C=matrix(y)
            return np.log(np.linalg.det((B+C)/2)/np.sqrt(np.linalg.det(B)*np.linalg.det(C)))
        discrepancy.append(float(abs((loss(eps)-loss(-eps))/(2*eps)-c).max()))
    assert err<1e-12 and max(discrepancy)<1e-8
    return dict(exchange_residual=err,derivative_error=discrepancy)

def hidden(m):
    # One phase per site. Compute every single-site erasure from amplitudes.
    def state(u):
        v=np.zeros(2**m,complex)
        v[0],v[-1]=1,np.exp(1j*m*u)
        return v/np.sqrt(2)
    def erased(a,k):
        b=np.moveaxis(a.reshape([2]*m),k,-1).reshape(-1,2)
        return b@b.conj().T
    x,y=state(0),state(.23)
    leak=max(abs(erased(x,k)-erased(y,k)).max() for k in range(m))
    d=1e-5
    v=(state(d)-state(-d))/(2*d)
    rate=float(np.vdot(v,v).real-abs(np.vdot(x,v))**2)
    assert leak<1e-14 and abs(rate-m*m/4)<1e-6
    return dict(sites=m,erased_max=leak,global_rate=rate,product_rate=m/4)
if __name__=='__main__':print(json.dumps(dict(currents=experiment(),phases=[hidden(m) for m in [2,3,5,8]]),indent=2))
