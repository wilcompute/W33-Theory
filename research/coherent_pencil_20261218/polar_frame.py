"""Verify the full 4 by 9 frame and count its dependent triples at the square torus."""
import numpy as np,itertools,json
from eta_seed import waves,X,Z
def run():
    q=np.arange(48)/48;x,y=np.meshgrid(q,q)
    b=np.array([(np.eye(4)[r]+(-1)**s*np.eye(4)[r+2])/np.sqrt(2) for r,s in itertools.product(range(2),repeat=2)])
    A=waves(4,1j,x.ravel(),y.ravel())@b.T
    V=waves(12,1j,x.ravel(),y.ravel())
    P=np.column_stack([np.delete(A,k,axis=1).prod(1) for k in range(4)])
    B=V.conj().T@P/len(V)
    err=np.linalg.norm(P-V@B)/np.linalg.norm(P)
    assert err<1e-12
    B/=np.linalg.norm(B,axis=0)
    orbit=np.array([np.linalg.matrix_power(X(12),4*i)@np.linalg.matrix_power(Z(12),4*j)@B
             for i,j in itertools.product(range(3),repeat=2)]).transpose(2,0,1).reshape(36,12).T
    assert np.allclose(orbit@orbit.conj().T,3*np.eye(12))
    assert np.allclose(abs(orbit.conj().T@orbit)**2,np.kron(np.eye(4),.75*np.eye(9)+.25*np.ones((9,9))))
    counts=[]
    for k in range(4):
        U=orbit[:,9*k:9*k+9]
        dep=[t for t in itertools.combinations(range(9),3) if np.linalg.matrix_rank(U[:,t],tol=1e-10)<3]
        assert len(dep)==12
        assert len(set(t for line in dep for t in itertools.combinations(line,2)))==36
        counts.append(len(dep))
    return dict(reconstruction=err,frame_rank=int(np.linalg.matrix_rank(orbit)),lines=counts,triples=dep,
      hilbert_schmidt_rank=int(np.linalg.matrix_rank(abs(orbit.conj().T@orbit)**2,tol=1e-10)))
if __name__=='__main__':print(json.dumps(run(),indent=2))