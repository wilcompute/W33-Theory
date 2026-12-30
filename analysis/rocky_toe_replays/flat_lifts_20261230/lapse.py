"""Conditional lapse coupling of a reversible scalar walk, including its source by variation."""
from lift import np,json,model
from dual import polar

def band(mu,N,k):
    B=N*np.sin(N*mu)/mu
    return np.arccos(np.cos(N*mu)-B*(2-np.cos(k)-np.cos(k)**2)/3)
def dispersion(mu):
    e=.0002
    kinetic=e**2/(2*(band(mu,1,e)-band(mu,1,0)))
    slope=(band(mu,1,0)-band(mu,1-e,0))/e
    b=np.sin(mu)/mu
    assert abs(kinetic-mu)<1e-6 and abs(slope-mu)<1e-8
    return dict(mu=mu,one_step_at_pi=np.cos(mu)-2*b,inertia=kinetic,passive=slope)
def trial(n,mu):
    X,w,l,*_=model(n,1)
    M=polar(X,w,l)
    V=M.sum(1)/3
    np.fill_diagonal(M,0)
    D=M/np.sqrt(V[:,None]*V)
    L=np.diag(M.sum(1)/V)-D
    D=np.eye(n)-L/np.diag(L).max()
    F=(2*np.eye(n)-D-D@D)/3
    def walk(N):
        b=np.sqrt(N*np.sin(N*mu)/mu)
        return np.diag(np.cos(mu*N))-F*np.outer(b,b)
    N=np.full(n,.86)
    value,Y=np.linalg.eigh(walk(N))
    weight=V/V.sum()
    assert abs(Y[:,-1]**2-weight).max()<1e-9
    def grad(N):
        return np.array([(np.arccos(np.linalg.eigvalsh(walk(N+d))[-1])-np.arccos(np.linalg.eigvalsh(walk(N-d))[-1]))/2e-5 for d in np.eye(n)*1e-5])
    err=abs(grad(N)-mu*weight).max()
    assert err<1e-7
    N[0]=.65
    W=walk(N)
    e,U=np.linalg.eigh(W)
    # A coin superposes paths of lengths one and two, local signs and a cancelling pair.
    T=D*np.sqrt(V[None,:]/V[:,None])
    b=N*np.sin(N*mu)/mu
    a=np.cos(N*mu)-2*b/3
    spare=1-abs(a)-2*b/3
    assert spare.min()>-1e-14
    records={}
    for i in range(n):
        for j in np.flatnonzero(T[i]>0):
            records[(i,j)]=b[i]*T[i,j]/3
            for k in np.flatnonzero(T[j]>0):
                records[(i,j,k)]=b[i]*T[i,j]*T[j,k]/3
    C=np.diag(a)
    for path,prob in records.items():
        C[path[0],path[-1]]+=np.sqrt(prob*records[path[::-1]])
    assert abs(C-W).max()<1e-10
    return dict(n=n,mu=mu,source_error=err,inhomogeneous_min_phase=np.arccos(e[-1]),
                flat_min_phase=.86*mu,path_error=abs(C-W).max(),paths=len(records))
if __name__=='__main__':print(json.dumps(dict(masses=[dispersion(m) for m in (.1,.4,.8,1.2)],worlds=[trial(24,m) for m in (.4,.8,1.2)]),indent=2))
