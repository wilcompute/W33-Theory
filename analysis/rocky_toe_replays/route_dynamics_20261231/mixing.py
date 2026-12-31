"""Geometric mixing from protected transport, including finite-speed leakage."""
import numpy as np,json
from scipy.linalg import expm
def check():
    I=np.eye(3)
    P=np.ones((3,3))/3
    D=np.kron(np.diag([0,1,0]),P)
    K=np.tile(I,(3,1))/np.sqrt(3)
    H=3*(np.eye(9)-K@K.T)
    J=lambda U:float((U[0,0]*U[1,1]*U[0,1].conj()*U[1,0].conj()).imag)
    U=expm(-2j*np.pi*P/3)
    assert np.max(abs(abs(U)**2-1/3))<1e-14 and abs(abs(J(U))-1/(6*np.sqrt(3)))<1e-14
    # Rotate one row once. Constant generator in rotating frame.
    runs=[]
    for t in [1,10,100,1000]:
        M=K.T@expm(-1j*(t*H+2*np.pi*D))@K
        runs.append(dict(time=t,loss=float(np.linalg.norm(I-M.conj().T@M,2)),
                         deviation=float(np.linalg.norm(U-M,2)),J=J(M)))
    assert runs[-1]['deviation']<0.004
    # Holonomy curvature sampled from independent row generators.
    E=[np.outer(x,y) for x in I for y in I]
    B=[z-z.T for z in E]+[1j*(z+z.T) for z in E]
    comm=np.array([(x@y-y@x).ravel() for x in B for y in B])
    rank=int(np.linalg.matrix_rank(np.c_[comm.real,comm.imag]))
    assert rank==8
    return dict(J=J(U),reverse=J(U.conj()),curvature_rank=rank,finite_speed=runs)
if __name__=='__main__':print(json.dumps(check(),indent=2))
