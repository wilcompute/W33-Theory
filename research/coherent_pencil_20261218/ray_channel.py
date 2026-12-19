"""Operational tests for three nonorthogonal CP2 fixed points."""
import numpy as np,json
from pathlib import Path
from tangent import columns
def run(x):
    a,b,f=x[:3]
    W=columns(x[:3],np.arccos(-f*np.tan(a)*np.tan(b)))
    G=W.conj().T@W
    assert np.min(abs(G))>0 and np.linalg.matrix_rank(G)==3
    inv=np.linalg.inv(W)
    p=np.linalg.eigvalsh(G)[0]
    K=np.sqrt(p)*inv
    assert np.allclose(K@W,np.sqrt(p)*np.eye(3))
    assert np.isclose(np.linalg.norm(K,2),1)
    D=np.diag([-1.,0.,1.])
    A=W@D@inv
    assert np.allclose(A@W,W@D)
    # projective flow dpsi/dt=A psi by conditioning on no jumps.
    gamma=np.linalg.eigvalsh((A+A.conj().T)/2)[-1]
    loss=2*gamma*np.eye(3)-A-A.conj().T
    assert np.min(np.linalg.eigvalsh(loss))>-1e-11
    return dict(unambiguous_equal_success=p,Gram=np.linalg.eigvalsh(G).tolist(),
        projection_norms=np.linalg.norm(inv,axis=1).tolist(),shift=gamma,
        no_jump_rates=(2*(gamma-np.diag(D))).tolist())
if __name__=='__main__':
    rows=json.load(open(Path(__file__).resolve().parents[2]/'data/toe_pass13000_flux.json'))
    print(json.dumps({k:run(rows[k]['x']) for k in ('12','3')},indent=2))
