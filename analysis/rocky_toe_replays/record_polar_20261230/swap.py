"""Source from one marginal of the coherent partial swap of Life 0.72."""
from records import np,json,sphere,decode

def trial(n):
    X,_=sphere(n,1)
    x=np.array([[0,1],[1,0]])
    y=np.array([[0,-1j],[1j,0]])
    z=np.diag([1,-1])
    gamma=np.array([np.kron(x,np.eye(2)),np.kron(y,np.eye(2)),np.kron(z,x),np.kron(z,y)])
    E=(np.eye(4)+np.einsum('na,aij->nij',X,gamma))/2
    R=1-np.einsum('nij,mji->nm',E/2,E).real
    w,M,V=decode(R)
    P=M/M.sum(1)[:,None]
    h=(P*R).sum(1)
    S=np.eye(16).reshape(4,4,4,4).transpose(1,0,2,3).reshape(16,16)
    # best and worst local visibility, including pre-existing anisotropy
    err=0.; example=None
    for i in range(n):
        b=np.argmin(X@X[i])
        for t in (.001,.2,.8):
            U=np.sqrt(1-t)*np.eye(16)+1j*np.sqrt(t)*S
            state=U@np.kron(E[i]/2,E[b]/2)@U.conj().T
            rho=np.trace(state.reshape(4,4,4,4),axis1=1,axis2=3)
            r=1-np.einsum('ij,nji->n',rho,E).real
            expected=t*(1-2*h[i])*R[i,b]
            obs=P[i]@(r-R[i])
            err=max(err,abs(obs-expected),abs(r-((1-t)*R[i]+t*R[b])).max())
            if i==0 and t==.2:example=[obs,expected]
    assert err<1e-10
    return dict(n=n,max_error=err,min_visibility=min(1-2*h),max_visibility=max(1-2*h),example=example)
if __name__=='__main__':print(json.dumps([trial(n) for n in (12,24,60,100,200)],indent=2))
