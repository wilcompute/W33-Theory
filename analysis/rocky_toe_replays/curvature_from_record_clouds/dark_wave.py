"""Linear drift for canonical tensor fields with local trace and forward divergence loss."""
from channels import basis
import numpy as np,json
def run(k):
    q=np.exp(1j*np.array(k))-1
    D=np.vstack([np.einsum('aij,j->ia',basis,q),np.trace(basis,axis1=1,axis2=2)])
    K=D.conj().T@D
    I=np.eye(6)
    w=np.linalg.norm(q)
    A=np.block([[-K/2,I],[-w*w*I,-K/2]])
    P=np.linalg.svd(D)[2].conj().T[:,4:]
    V=np.vstack([P,-1j*w*P])
    assert np.linalg.norm(A@V+1j*w*V)<1.e-11
    values=np.linalg.eigvals(A)
    keep=abs(values.real)<1.e-10
    assert sum(keep)==4 and max(values.real)<1.e-10
    return dict(k=k,frequency=w,positive_dark=int(sum(keep&(values.imag>0))),
        slowest_bright=-max(values.real[~keep]),noise_projection=np.linalg.norm(D@P))
if __name__=='__main__':
    print(json.dumps([run([a,.7*a,-.4*a]) for a in (.4,.2,.1,.05,.025)],indent=2))
