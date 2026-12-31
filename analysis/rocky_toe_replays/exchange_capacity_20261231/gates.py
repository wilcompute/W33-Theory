"""Deterministic encoded gates with a supplied code reflection and one ancillary qubit."""
from parent import *
def run():
    K,Q,ops=model()
    ij=list(combinations(range(6),2))
    C=ops[0];W=ops[3*ij.index((0,3))+1]
    A=C@W
    B=C@ops[3*ij.index((0,2))]
    basis=np.kron(np.array([[1.],[0.]]),K)
    reflect=np.eye(50)-2*basis@basis.T
    out=[]
    X=np.array([[0.,1.],[1.,0.]])
    for U,amp,k,goal in [(A,sqrt(3)/4,2,X),(B,.25,3,np.array([[-1,sqrt(3)],[-sqrt(3),-1]])/2)]:
        x=np.sin(np.pi/(4*k+2))/amp
        y=np.sqrt(1-x*x)
        V=np.kron(np.array([[x,-y],[y,x]]),U)
        z=V@basis
        for _ in range(k):z=-V@reflect@V.T@reflect@z
        err=float(np.linalg.norm(z-basis@goal))
        assert err<1e-12
        out.append(dict(iterations=k,amplitude=amp,error=err))
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
