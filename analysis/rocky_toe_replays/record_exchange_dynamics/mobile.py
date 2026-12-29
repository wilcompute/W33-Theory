"""Distinguishable mobile particles, no direct pair term. Exact finite Hilbert space."""
import numpy as np,json
from response import ring

def test(n=6):
    H,Z=ring(n)
    N=len(H)
    e,V=np.linalg.eigh(H)
    T=np.roll(np.eye(n),1,axis=0)
    T=-.13*(T+T.T)
    K=np.kron(T,np.eye(n))+np.kron(np.eye(n),T)
    dist=np.abs(np.arange(n)[:,None]-np.arange(n))
    dist=np.minimum(dist,n-dist).flatten()
    out=[]
    for g,b in [(0.,0.),(.65,.65),(.65,-.65)]:
        A=np.kron(K,np.eye(N))
        for l in range(n*n):
            sl=slice(l*N,(l+1)*N)
            A[sl,sl]+=H-g*Z[l//n]-b*Z[l%n]
        from scipy.sparse.linalg import eigsh,expm_multiply
        from scipy.sparse import csr_matrix
        A=csr_matrix(A)
        val,y=eigsh(A,k=1,which='SA',v0=np.ones(A.shape[0]),tol=1e-12)
        pair=lambda x:(x.reshape(n*n,N)**2).sum(1)
        p=pair(y)
        # Quench from delocalized particles and unperturbed bath ground state.
        init=np.kron(np.ones(n*n)/n,V[:,0])
        states=expm_multiply(-1j*A,init,start=0,stop=24,num=97)
        coc=[];records=[]
        for state in states:
            W=state.reshape(n*n,N)
            assert abs(np.linalg.norm(W)-1)<1e-10
            coc.append(float(np.sum(abs(W[dist==0])**2)))
            rho=W@W.conj().T
            records.append(float(1-np.linalg.norm(rho)**2))
        out.append(dict(charges=[g,b],ground_energy=float(val[0]),mean_distance=dist@p,
            ground_coincidence=p[dist==0].sum(),mean_dynamic=np.mean(coc[1:]),
            peak_impurity=max(records),coincidence=coc,impurity=records,times_0_6_12_18_24=coc[::24]))
    assert out[1]['ground_coincidence']>out[0]['ground_coincidence']>out[2]['ground_coincidence']
    return out
if __name__=='__main__':print(json.dumps(test(),indent=2))
