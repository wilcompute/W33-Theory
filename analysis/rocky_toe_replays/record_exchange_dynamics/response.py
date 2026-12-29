"""Record susceptibility in an interacting six-spin ring. No Gaussian assumption."""
import numpy as np
import json

def ring(n=6):
    def site(i,M):
        return np.kron(np.kron(np.eye(2**i),M),np.eye(2**(n-i-1)))
    X=[site(i,np.array([[0.,1.],[1.,0.]])) for i in range(n)]
    Z=[site(i,np.diag([1.,-1.])) for i in range(n)]
    return sum(-X[i]-.4*Z[i]@Z[(i+1)%n]-.15*Z[i] for i in range(n)),Z

def recover(H,Z):
    e,U=np.linalg.eigh(H)
    v=U[:,0]
    gaps=e[1:]-e[0]
    M=np.stack([v@z@U[:,1:] for z in Z])
    chi=(2*M/gaps)@M.T
    dt=.2
    assert dt*gaps.max()<np.pi
    def curvature(V,h=.001):
        ground=lambda d:np.linalg.eigvalsh(H+d*V)[0]
        return (2*e[0]-ground(h)-ground(-h))/h**2
    direct=(curvature(Z[0]+Z[2])-curvature(Z[0]-Z[2]))/4
    assert abs(direct-chi[0,2])<1.e-6
    # Finite branch evolution from the original ground state.
    V=Z[0]+Z[2]
    times=dt*np.arange(1,64,2)
    m=M[0]+M[2]
    expected=(1-np.cos(times[:,None]*gaps))@(m/gaps)**2
    def echo(h):
        d,P=np.linalg.eigh(H+h*V)
        return np.exp(-1j*np.outer(times,d-e[0]))@(v@P)**2
    def contrast(h):
        return -(np.log(abs(echo(h)))+np.log(abs(echo(-h))))/(2*h*h)
    D=(4*contrast(.001)-contrast(.002))/3
    err=max(abs(expected-D))
    assert err<1e-6
    rows=[]
    for N in (63,511,4095,32767):
        n=np.arange(1,N+1,2)
        w=8/(dt*np.pi)*np.sum((1-np.cos(dt*n[:,None]*gaps))/(n[:,None]*gaps)**2,axis=0)
        estimate=(M*w)@M.T
        remainder=np.linalg.eigvalsh(chi-estimate)
        bound=16/(np.pi*dt*N)*np.linalg.norm(M/gaps,2)**2
        assert remainder.min()>-1e-11 and remainder.max()<bound
        rows.append(dict(N=N,estimated_row=estimate[0].tolist(),error_norm=max(remainder),bound=bound))
    # Same sampled record at every integer time. The static response differs.
    a=np.pi/3
    b=2*np.pi-a
    assert np.max(abs(np.cos(a*np.arange(50))-np.cos(b*np.arange(50))))<1e-12
    return dict(gaps=[min(gaps),max(gaps)],dt=dt,energy_check=direct,echo_error=err,
                exact_row=chi[0].tolist(),partial=rows,alias_ratio=b/a)
if __name__=='__main__':print(json.dumps(recover(*ring()),indent=2))
