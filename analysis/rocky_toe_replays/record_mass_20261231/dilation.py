"""Coherent empirical CDF controls for the nonlinear wall. No free copies assumed."""
import numpy as np,json,itertools as it
def rotate(v,z,g):
    b=np.empty_like(v)
    s=g*z;c=np.sqrt(1-s*s)
    b[1:,0]=c*v[:-1,0]-s*v[1:,1]
    b[:-1,1]=s*v[:-1,0]+c*v[1:,1]
    b[0,0]=v[0,1];b[-1,1]=v[-1,0]
    return b
def run():
    rng=np.random.default_rng(51)
    v=rng.normal(size=(4,2))+1j*rng.normal(size=(4,2))
    v/=np.linalg.norm(v)
    g=.8
    p=np.sum(abs(v)**2,axis=1);m=2*np.cumsum(p)[:-1]-1
    aim=rotate(v,m,g).ravel()
    rows=[]
    from scipy.special import gammaln
    for n in (1,2,4,8,16,32):
        rho=np.zeros((8,8),complex)
        for cut in it.combinations(range(n+3),3):
            b=np.diff([-1,*cut,n+3])-1
            prob=np.exp(gammaln(n+1)-sum(gammaln(b+1))+b@np.log(p))
            f=rotate(v,2*np.cumsum(b)[:-1]/n-1,g).ravel()
            rho+=prob*np.outer(f,f.conj())
        assert abs(np.trace(rho)-1)<1e-12
        loss=float(1-np.vdot(aim,rho@aim).real)
        bound=g*g/((1-g*g)*n)
        assert 0<loss<bound
        rows.append(dict(copies=n,infidelity=loss,purity=float(np.trace(rho@rho).real),bound=bound))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))
