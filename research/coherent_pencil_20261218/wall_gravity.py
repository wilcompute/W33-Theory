"""A staggered free spin-two control and the wall translation form factor."""
import numpy as np,json,itertools
def run():
    I=np.eye(3)
    B=np.array([np.diag(v) for v in I]+[(np.outer(a,b)+np.outer(b,a))/np.sqrt(2) for a,b in itertools.combinations(I,2)])
    trace=B.trace(axis1=1,axis2=2)
    K=np.eye(6)-np.outer(trace,trace)/2
    rows=[]
    for n in [5,8,12,16]:
        q=2*np.sin(np.indices((n,n,n)).reshape(3,-1).T*np.pi/n)[1:]
        d=(q*q).sum(1)
        F=np.einsum('aij,nj->nia',B,q)
        C=d[:,None]*trace-np.einsum('ni,nia->na',q,F)
        assert np.max(abs(F@C[:,:,None]))<1e-11
        # spatial linearized Einstein operator (twice the tensor)
        G=d[:,None,None]*np.eye(6)-2*F.transpose(0,2,1)@F
        G+=d[:,None,None]*np.outer(trace,trace)
        G-=C[:,:,None]*trace[None,None,:]+trace[None,:,None]*C[:,None,:]
        assert np.max(abs(F@G))<1e-10
        # time preservation of the Hamiltonian constraint
        assert np.allclose(C@K,-np.einsum('ni,nia->na',q,F))
        T=np.concatenate([F,np.broadcast_to(trace,(len(q),1,6))],axis=1)
        _,s,V=np.linalg.svd(T)
        assert s.min()>1e-8
        U=V[:,-2:].transpose(0,2,1)
        assert np.allclose(K@G@U,d[:,None,None]*U)
        rows.append(dict(n=n,nonzero=len(q),min_rank_scale=float(s.min()),gauge_error=float(np.max(abs(F@G)))))
    x=np.linspace(-18,18,18001)
    rho=.75/np.cosh(x)**4
    var=float(sum(x*x*rho)*.002)
    assert abs(var-(np.pi**2/12-.5))<1e-10
    values=[]
    for p in [.1,.5,1,2,5]:
        f=float(sum(np.cos(p*x)*rho)*.002)
        assert abs(f-(1+p*p/4)*np.pi*p/2/np.sinh(np.pi*p/2))<1e-10
        values.append([p,f])
    return dict(staggered=rows,variance=var,form_factor=values)
if __name__=='__main__':print(json.dumps(run(),indent=2))