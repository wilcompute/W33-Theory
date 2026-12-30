"""Quotient by the infinitesimal vertex motions. Compare the three mobility laws."""
from dual import model,np,json
from scipy.linalg import eigvalsh
def trial(n,seed):
    X,w,l,H,P=model(n,seed)
    i,j=w.E.T
    a=np.mean(l)
    D=np.eye(n)[i]-np.eye(n)[j]
    arc=(np.eye(n)[i]+np.eye(n)[j])*l[:,None]/2
    s,Q=np.linalg.eigh(H)
    use=abs(s)>1e-7
    s=s[use]; Q=Q[:,use]
    mass=-P.T@(H@P).sum(axis=1)
    assert min(mass)>0
    def block(P):return Q.T@P@D.T/a
    B=block(P*(mass.mean()/mass))
    U,t,_=np.linalg.svd(B,full_matrices=False)
    assert sum(t>1e-7)==n-5
    U=U[:,:n-5]; t=t[:n-5]
    H1=U.T@(s[:,None]*U)
    assert eigvalsh(H1)[0]>0
    proj=np.linalg.solve(H1,U.T*s)
    loss=proj@proj.T
    bound=float(eigvalsh(loss,np.diag(t*t))[-1])
    def rate(B,k):
        J=a*(np.eye(len(s))-k*(B@B.T))*s
        z=np.linalg.eigvals(J)
        return [int(sum(z.real>1e-7)),float(max(z.real))]
    ks=[2.,10.,100.,float(1.05*bound)]
    old=block(arc);unweighted=block(P)
    rows=[dict(k=k,arc=rate(old,k),chord=rate(unweighted,k),balanced=rate(B,k)) for k in ks]
    assert rows[-1]['balanced'][1]<0
    return dict(n=n,seed=seed,upper_threshold=bound,runs=rows)
if __name__=='__main__':print(json.dumps([trial(n,s) for n,s in [(24,1),(60,1),(100,2),(120,1),(150,5)]],indent=2))
