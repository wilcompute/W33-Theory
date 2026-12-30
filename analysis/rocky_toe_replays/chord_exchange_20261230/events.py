"""Independent local kicks, exact mean-square step bound on the linear physical quotient."""
from dual import model,np,json
from scipy.linalg import eigvalsh
def kicks(n=18,k=.5):
    X,w,l,H,P=model(n,1)
    a=l.mean()
    i,j=w.E.T
    mass=-P.T@(H@P).sum(axis=1)
    B=(P*(mass.mean()/mass))@(np.eye(n)[i]-np.eye(n)[j]).T/a
    e,Q=np.linalg.eigh(H)
    s=abs(e)>1.e-7
    Q=Q[:,s]; h=np.diag(e[s])
    U=np.linalg.svd(Q.T@B,full_matrices=False)[0][:,:n-5]
    J=U@np.linalg.solve(U.T@h@U,U.T@h)
    # reverse the sign of H on the H-orthogonal negative complement
    G=h@(2*J-np.eye(len(h)))
    G=(G+G.T)/2
    F=np.column_stack((Q.T,Q.T@B))
    gain=np.r_[np.ones(w.m),-k*np.ones(w.m)]*a
    scores=gain[:,None]*(F.T@h)
    L=F@scores
    R=-(G@L+L.T@G)
    R=(R+R.T)/2
    S=scores.T@(np.sum(F*(G@F),axis=0)[:,None]*scores)
    threshold=1/eigvalsh(S,R)[-1]
    dt=threshold*.7
    rho=eigvalsh(dt*(R-dt*S),G)[0]/len(scores)
    assert rho>0 and eigvalsh(G)[0]>0
    # exact second moment on an arbitrary initial mode versus one-step enumeration
    x=np.random.default_rng(7).normal(size=len(h))
    Y=x[:,None]+dt*F*(scores@x)
    observed=np.mean(np.sum(Y*(G@Y),axis=0))/(x@G@x)
    predicted=1-dt*x@(R-dt*S)@x/(x@G@x*len(scores))
    assert abs(observed-predicted)<1e-12
    return dict(n=n,channels=len(scores),step_limit=float(threshold),step=float(dt),
                guaranteed_fraction=float(rho),sample_fraction=float(1-observed),
                above_limit_min=float(eigvalsh(R-1.1*threshold*S,G)[0]))
if __name__=='__main__':print(json.dumps([kicks(n) for n in (18,24,60)],indent=2))
