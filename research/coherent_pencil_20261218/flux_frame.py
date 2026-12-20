"""From quaternionic ruling coefficients to the nine measured Landau operators."""
import numpy as np,json,sys,itertools
from pathlib import Path
from ruling_distance import lifts
sys.path.insert(0,str(Path('../../analysis').resolve()))
from toe_pass13021_flux import modes,overlap
def run():
    M,_=lifts()
    F=M.reshape(24,9)/np.sqrt(8)
    P,x,y=modes()
    ij=list(itertools.product(range(-1,2),repeat=2))
    W=np.array([overlap(P,np.exp(2j*np.pi*(a*x+b*y)))*np.exp(np.pi*(a*a+b*b)/6) for a,b in ij])
    A=W.reshape(9,9).T/np.sqrt(3)
    U=F@A
    err=lambda a:float(abs(a).max())
    assert err(U.conj().T@U-np.eye(9))<1e-12 and err(U@U.conj().T-F@F.T)<1e-12
    L=[];R=[];prod=[];point=[]
    def embed(m):return F@m.ravel()
    def recover(v):return (F.T@v).reshape(3,3)
    for g in M:
        for m in W:
            a=embed(m)
            for B,expected,errors in [(M@g,m@g.T,R),(g@M,g.T@m,L)]:
                pull=(B.reshape(24,9)@m.ravel())/np.sqrt(8)
                errors.append(err(recover(pull)-expected))
    for a,b in itertools.product(W,repeat=2):
        u,v=embed(a),embed(b)
        # normalized group convolution
        conv=np.einsum('g,gij->ij',u,M)@recover(v)/np.sqrt(8)
        prod.append(err(conv-a@b))
        point.append(err(recover(u*v)-a@b))
    assert max(L+R+prod)<1e-12
    # kernel of the Hesse multiplication, cubic monomials in sampled wavefunctions
    shape=[]
    for tau in [.65,1,1.5,2,3,4,6]:
        Q,_,_=modes(n=72,tau=1j*tau)
        s=(Q**3).sum(0);p=Q.prod(0)
        k=np.vdot(p,s)/np.vdot(p,p)
        residual=np.linalg.norm(s-k*p)/np.linalg.norm(s)
        assert residual<1e-9
        # norm on symmetric three-tensors, xyz corresponds to six entries 1/6
        shape.append(dict(tau=tau,k=[float(k.real),float(k.imag)],error=float(residual),
                         invariant_fraction=float(abs(k)**2/(18+abs(k)**2))))
    return dict(unitarity=err(U.conj().T@U-np.eye(9)),left=max(L),right=max(R),convolution=max(prod),
                pointwise=max(point),hesse=shape,frame=[np.round(t,12).tolist() for t in [U.real,U.imag]])
if __name__=='__main__':print(json.dumps(run(),indent=2))