"""Direct amplitude check of the local coherent digit splitter."""
import numpy as np, json
from ladder import roots,word

def test(k):
    n=3**k;m=n//3;r=next(x for x in roots(3,k) if x%3==1)
    u=(1,1,r);v=(1,-1,0)
    # Each row is output |low,t>, coefficient <E_low|Z^(t*u_i) Pi_(t*u_i)|x>.
    # E† Z^... already has the correct spectral support, so Pi may be removed.
    W=[]
    for ui in u:
        mat=np.zeros((n,n),complex)
        for t in range(3):
            for x in range(n):
                mat[3*(x%m)+t,x]=np.exp(2j*np.pi*(t*ui*x%n)/n)/np.sqrt(3)
        assert np.max(abs(mat@mat.conj().T-np.eye(n)))<1e-12
        W.append(mat)
    residual=0
    # actual tensor vector through local unitary W for each lower logical basis state
    for j in range(m):
        psi=np.zeros((n,n,n),complex)
        for a in range(n):
            for t in range(3):
                psi[word(u,v,a,j+m*t,n)]=1/np.sqrt(3*n)
        # Sparse nonzero inputs; direct 27 local outputs per input.
        output=np.zeros_like(psi)
        for x in zip(*np.nonzero(psi)):
            for t in range(3):
                for s in range(3):
                    for z in range(3):
                        y=(3*(x[0]%m)+t,3*(x[1]%m)+s,3*(x[2]%m)+z)
                        output[y]+=psi[x]*W[0][y[0],x[0]]*W[1][y[1],x[1]]*W[2][y[2],x[2]]
        target=np.zeros_like(psi)
        for a in range(m):
            w=word(tuple(x%m for x in u),v,a,j,m)
            for t in range(3):target[tuple(3*x+t for x in w)]=1/np.sqrt(3*m)
        residual=max(residual,float(np.max(abs(output-target))))
    assert residual<1e-12
    return dict(n=n,logical_basis=m,max_amplitude_error=residual)
if __name__=='__main__':print(json.dumps([test(k) for k in (2,3,4)],indent=2))
