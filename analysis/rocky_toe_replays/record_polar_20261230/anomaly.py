"""The reference schedule is held fixed during the hidden-axis probe."""
from records import np,json,sphere,decode,inverse

def projectors(Y):
    x=np.array([[0,1],[1,0]])
    y=np.array([[0,-1j],[1j,0]])
    z=np.diag([1,-1])
    gamma=np.array([np.kron(x,np.eye(2)),np.kron(y,np.eye(2))]+[np.kron(z,a) for a in (x,y,z)])
    E=(np.eye(4)+np.einsum('na,aij->nij',Y,gamma))/2
    assert abs(E@E-E).max()<1e-12
    return 1-np.einsum('nij,mji->nm',E/2,E).real

def test(n,seed=1):
    X,_=sphere(n,seed)
    R=projectors(np.c_[X,np.zeros(n)])
    w,M,V=decode(R)
    i,j=w.E.T
    L=np.diag(M.sum(1))-M
    base=np.arccos(1-2*R[i,j])
    F=np.flatnonzero((w.T==0).any(1))
    far=~np.isin(w.E,np.unique(w.T[F])).all(1)
    out=[]
    for a in (.04,.02,.01):
        Y=np.c_[X,np.zeros(n)]
        Y[0,:4]*=np.cos(a);Y[0,4]=np.sin(a)
        U=projectors(Y)
        l=np.arccos(1-2*U[i,j])
        g=w.gap(l)
        deriv=.5*w.second(base)@((i==0)/np.tan(base)) if n<=100 else None
        strength=(M*(U-R)).sum(1)
        assert np.allclose(strength.sum(),(1-np.cos(a))*(M[0].sum()-3*V[0]))
        assert abs(g[far]).max()<1e-9 and g.min()<0<g.max()
        out.append(dict(angle=a,lo=g.min(),hi=g.max(),far=abs(g[far]).max(),total=strength.sum(),
                        relative_taylor=None if deriv is None else np.linalg.norm(g/a**2-deriv)/np.linalg.norm(deriv)))
    # Poisson response, total load normalized for shape comparison only
    b=strength/strength.sum()-V/V.sum()
    f=np.linalg.solve(L+np.outer(V,V)/V.sum(),b)
    chi=np.arccos(np.clip(X@X[0],-1,1))
    keep=(M[0]==0)&(np.arange(n)!=0)
    pred=(np.pi-chi[keep])/np.tan(chi[keep])/(4*np.pi**2)
    def center(v):return v-np.average(v,weights=V[keep])
    rel=np.linalg.norm(center(f[keep])-center(pred))/np.linalg.norm(center(pred))
    return dict(n=n,seed=seed,rows=out,source_per_angle_squared=strength.sum()/a**2,
                exterior_samples=int(keep.sum()),exterior_rms=rel,flux_error=abs(L@f-b).max())

def counts(n=60):
    X,_=sphere(n,1)
    R=(1-X@X.T)/2
    w,M,V=decode(R)
    P=M/M.sum(1)[:,None]
    h=(P*R).sum(1)
    Q=P/h[:,None]
    assert abs(Q-2*M/V[:,None]/3).max()<1e-10
    rng=np.random.default_rng(77)
    rows=[]
    for N in (10000,100000,1000000,10000000):
        errors=[]
        for k in range(20):
            B=np.array([rng.multinomial(N,row) for row in P])
            fails=rng.binomial(B,np.clip(R,0,1)).sum(1)
            G,s=inverse(B/fails[:,None])
            errors.append(np.sqrt(np.mean((G-X@X.T)**2))/2)
        rows.append(dict(attempts_per_site=N,median_rms=np.median(errors),worst_rms=max(errors)))
    return rows
if __name__=='__main__':print(json.dumps(dict(counts=counts(),defects=[test(n) for n in (24,60,100,200,400,800)]),indent=2))
