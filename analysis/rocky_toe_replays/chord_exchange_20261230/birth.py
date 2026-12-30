"""Refine a curved cell inside an off-shell complex without changing the old deficits."""
from dual import model,World,np,json
def insert(w,Tindex,l):
    v=w.T[Tindex];n=w.N
    T=np.vstack((np.delete(w.T,Tindex,0),[np.r_[np.delete(v,i),n] for i in range(4)]))
    r=World(T,n+1)
    old=np.flatnonzero(r.E[:,1]<n)
    new=np.flatnonzero(r.E[:,1]==n)
    assert np.array_equal(r.E[old],w.E)
    def lengths(y):
        G=np.eye(4,dtype=y.dtype)
        ij=np.triu_indices(4,1)
        G[ij]=np.cos(y[w.id[Tindex]])
        G=G+G.T-np.eye(4)
        a=np.array([.17,.21,.29,.33])
        z=np.empty(r.m,dtype=y.dtype);z[old]=y
        z[new]=np.arccos(G@a/np.sqrt(a@G@a))
        return z
    J=np.zeros((r.m,w.m));J[old]=np.eye(w.m)
    for j in w.id[Tindex]:
        p=l.astype(complex);p[j]+=1.e-25j
        J[:,j]=lengths(p).imag/1.e-25
    return r,lengths(l),old,new,J

def experiment(seed):
    X,w,l,_,_=model(18,seed)
    Y=X[w.T]
    k=np.argmax(abs(np.linalg.det(Y)))
    rng=np.random.default_rng(711+seed)
    l=l*(1+.0002*rng.normal(size=w.m))
    r,z,o,b,J=insert(w,k,l)
    a=w.gap(l); g=r.gap(z)
    H=w.second(l); F=r.second(z)
    h=F[np.ix_(b,b)]
    eig=np.linalg.eigvalsh(h)
    W=np.eye(r.m)[o]
    # Linearized coordinate transformation q'=(x,y-Lx), L=J[b].
    A=np.vstack((W,np.eye(r.m)[b]-J[b]@W))
    K=A.T@A
    pull=max(abs(J.T@F@J-H).max(),abs(F@J-W.T@H).max())
    assert np.max(abs(g-W.T@a))<1e-10 and pull<1e-9 and eig[-1]>0 and abs(eig[:-1]).max()<1e-10
    wrong=np.linalg.norm(J.T@J-np.eye(w.m),ord=2)
    return dict(seed=seed,old_gap_max=abs(a).max(),gap_error=abs(g-W.T@a).max(),
        tangent_error=pull,internal_eigenvalues=eig.tolist(),mass_error=abs(J.T@K@J-np.eye(w.m)).max(),
        naive_mass_error=wrong)
if __name__=='__main__':print(json.dumps([experiment(s) for s in (1,2,3)],indent=2))
