"""Long-wavelength static gradient response for a composite in a local inertial frame."""
import numpy as np,json
I=np.eye(2); X=I[::-1]; Z=np.diag([1.,-1.])
def test(g):
    bare=3*np.eye(4)+.45*np.kron(Z,I)+.31*np.kron(I,Z)
    M=bare+g*np.kron(X,X)
    assert np.linalg.eigvalsh(M).min()>0
    A=np.linalg.inv(M)
    # Solve the real-symmetric inverse problem using diagonal and pair superposition probes.
    basis=[(np.outer(u,v)+np.outer(v,u))/2 for i,u in enumerate(np.eye(4)) for v in np.eye(4)[i:]]
    probes=[(u+v)/np.linalg.norm(u+v) for i,u in enumerate(np.eye(4)) for v in np.eye(4)[i:]]
    def response(Q):return (A@Q+Q@A)/2
    W=np.array([[x@response(q)@x for q in basis] for x in probes])
    Q=np.einsum('i,ijk->jk',np.linalg.solve(W,np.ones(len(W))),basis)
    assert np.max(abs(Q-M))<1e-12
    dev=np.linalg.eigvalsh(response(bare))
    bell=np.array([1,0,0,1])/np.sqrt(2)
    return dict(binding=g,rank=int(np.linalg.matrix_rank(W)),inverse_error=np.max(abs(Q-M)),
        bare_range=[dev[0],dev[-1]],bare_bell=bell@response(bare)@bell,
        full_bell=bell@response(M)@bell)
if __name__=='__main__':print(json.dumps([test(g) for g in (0.,.3,.9)],indent=2))
