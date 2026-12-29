"""Six complex components from a symmetric 3x3 matrix. Nontrivial SU(3) holonomy."""
from itertools import combinations
import numpy as np,json
from scipy.linalg import expm,block_diag
I=np.eye(3)
B=np.stack([np.diag(a) for a in I]+[(np.outer(a,b)+np.outer(b,a))/np.sqrt(2) for a,b in combinations(I,2)])
def six(U):
    return np.einsum('aij,bij->ab',B,U@B@U.T)
def run():
    rng=np.random.default_rng(42)
    def gen():
        A=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3))
        A=A-A.conj().T
        return expm(.21*(A-I*np.trace(A)/3))
    n=5
    local=[gen() for _ in range(n)]
    flat=[I]*n
    link=[gen() for _ in range(n)]
    def stiffness(U):
        d=-np.eye(n*6,dtype=complex).reshape(n,6,n,6)
        for i,V in enumerate(U):d[(i+1)%n,:,i,:]=six(V)
        d=d.reshape(n*6,n*6)
        return d.conj().T@d
    K=stiffness(link)
    L=stiffness([local[(i+1)%n]@u@local[i].conj().T for i,u in enumerate(link)])
    P=block_diag(*map(six,local))
    a=np.linalg.eigvalsh(K)
    W=np.eye(3)
    for u in link:W=u@W
    phases=np.angle(np.linalg.eigvals(six(W)))
    pred=np.sort([2-2*np.cos((2*np.pi*k+t)/n) for k in range(n) for t in phases])
    z=rng.normal(size=6)+1j*rng.normal(size=6)
    cubic=lambda x:np.linalg.det(np.einsum('i,ijk->jk',x,B))
    err=max(abs(cubic(six(u)@z)-cubic(z)) for u in link)
    cov=np.max(abs(L-P@K@P.conj().T))
    gap=np.sqrt(max(a[0],0))
    flat_null=int((np.linalg.eigvalsh(stiffness(flat))<1e-9).sum())
    assert err<1e-12 and cov<1e-12 and np.allclose(a,pred) and gap>1e-5 and flat_null==6
    # Response of the real and imaginary quadratures, encoded as a Hermitian matrix
    lam,U=np.linalg.eigh(K)
    om=np.sqrt(lam)
    j=np.arange(1,32768,2)
    chi=4/np.pi*np.sum((1-np.cos(j[:,None]*om))/j[:,None]**2,axis=0)/om**3
    response=(U*chi)@U.conj().T
    rel=np.linalg.norm(response-np.linalg.inv(K))/np.linalg.norm(np.linalg.inv(K))
    assert rel<.01
    return dict(cubic_error=err,covariance_error=cov,flat_null=flat_null,gap=gap,
                spectral_error=max(abs(pred-a)),response_error=rel)
if __name__=='__main__':print(json.dumps(run(),indent=2))
