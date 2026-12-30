"""Quantum walk of the counted comparison kernel. Tests passive phase and active source separately."""
from contest import np,json,decode,sphere
from scipy.linalg import eigh

def walk(n,mu):
    X,_=sphere(n,1)
    R=(1-X@X.T)/2
    w,M,V=decode(R)
    P=M/M.sum(1)[:,None]
    h=(P*R).sum(1)
    eta=.75*h.min()
    T=np.eye(n)+eta*(P-np.eye(n))/h[:,None]
    i,j=np.where(T>0)
    ix={(a,b):k for k,(a,b) in enumerate(zip(i,j))}
    rev=[ix[b,a] for a,b in zip(i,j)]
    A=np.zeros((len(i),n)); A[np.arange(len(i)),i]=np.sqrt(T[i,j])
    W=(2*A@A.T-np.eye(len(i)))[rev]
    D=A.T@A[rev]
    B=(np.eye(n)-P)/h[:,None]
    err=abs(D-(np.eye(n)-eta*B)*np.sqrt(V[:,None]/V)).max()
    assert err<1e-10
    I=np.eye(len(i))
    c,s=np.cos(mu),np.sin(mu)
    U=np.block([[c*W,-1j*s*I],[-1j*s*I,c*W.T]])
    v,Y=eigh(D)
    # The response to a local internal flip on a normalized travelling state
    residual=0.;clock=0.;identity=0.
    for d,y in zip(v[:-1],Y.T[:-1]):
        k=np.arccos(d)
        a=A@y
        z=np.exp(-1j*k)
        r=a-z*a[rev]
        r/=np.linalg.norm(r)
        # W(a-z Sa) = z (a-z Sa)
        om=np.arccos(c*d)
        u=np.r_[r,((c*z-np.exp(-1j*om))/(1j*s))*r]
        u/=np.linalg.norm(u)
        residual=max(residual,abs(U@u-np.exp(-1j*om)*u).max())
        read=2*np.vdot(*np.split(u,2)).real
        speed=c*np.sin(k)/np.sin(om)
        clock=max(clock,abs(read-s/np.sin(om)))
        identity=max(identity,abs(read**2+speed**2-1))
    assert max(residual,clock,identity)<1e-9
    # changing local attempt fractions changes stationary state, not the gap
    hr=h.copy();hr[0]*=1.4
    T2=np.eye(n)+eta*(P-np.eye(n))/hr[:,None]
    lam=eigh(np.sqrt(T2*T2.T),eigvals_only=True)[-1]
    return dict(n=n,mu=mu,compression=err,eigen_error=residual,clock=clock,identity=identity,
                shifted_gap=np.arccos(c*lam),active_min=min(M.sum(1)*(1-2*h)),
                active_max=max(M.sum(1)*(1-2*h)))
def mass(mu):
    # Kinetic mass is inverse curvature with respect to spectral phase
    f=lambda k:np.arccos(np.cos(mu)*np.cos(k))
    eps=1e-4
    mass=eps**2/(2*(f(eps)-f(0)))
    return dict(mu=mu,inertial=mass,exact=np.tan(mu),naive_ratio=mu/mass,
                tuned_ratio=np.tan(mu)/mass)
if __name__=='__main__':print(json.dumps(dict(walks=[walk(n,.4) for n in (12,24,60)],
                    masses=[mass(m) for m in (.1,.4,.8,1.2)]),indent=2))
