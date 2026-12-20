"""Induced Ricci tensor by Gauss, bundle topology and homogeneous variation."""
import numpy as np,json
from scipy.optimize import brentq


def immersion(x):
    a=np.r_[1,x[1]+1j*x[2]]
    b=np.r_[1,x[3::2]+1j*x[4::2]]
    z=np.exp(1j*x[0])*np.kron(a,b)/np.linalg.norm(a)/np.linalg.norm(b)
    return np.r_[z.real,z.imag]

def run():
    E=np.eye(9)
    h=.0001
    D=np.array([(immersion(h*i)-immersion(-h*i))/(2*h) for i in E])
    assert np.allclose(D@D.T,E)
    B=np.array([[(immersion(h*(i+j))+immersion(-h*(i+j))-immersion(h*(i-j))-immersion(h*(j-i)))/(4*h*h) for j in E] for i in E])@(np.eye(16)-D.T@D)
    Ric=np.einsum('iik,abk->ab',B,B)-np.einsum('iak,ibk->ab',B,B)
    assert np.allclose(Ric,np.diag([8,2,2]+[6]*6),atol=1e-6)
    def ric(r,t):return np.array([4-2*t,8/r-2*t/r**2,2*t*(1+3/r**2)])
    r=brentq(lambda s:s**3-4*s**2+4*s-6,2,5)
    t=2*r*r/(2*r*r+3)
    assert np.ptp(ric(r,t))<1e-9
    # Scale-invariant scalar curvature S * Vol^(2/9), omit constant.
    def action(x):
        a,b=np.exp(x)
        return ric(a,b)@[2,6,1]*(a**3*np.sqrt(b))**(2/9)
    x=np.log([r,t])
    def diff(v):return (action(x+h*v)+action(x-h*v)-2*action(x))/h**2
    p,q=np.eye(2)
    k=(diff(p+q)-diff(p-q))/4
    Hess=np.linalg.eigvalsh([[diff(p),k],[k,diff(q)]])
    assert Hess[0]<0<Hess[1]
    # Gysin maps in the monomial bases, multiply by x+y.
    bases=[[(i,j) for i in range(2) for j in range(4) if i+j==d] for d in range(6)]
    ranks=[0]
    for b,c in zip(bases,bases[1:]):
        M=np.array([[int((i-m,j-n) in [(0,1),(1,0)]) for m,n in b] for i,j in c])
        ranks.append(int(np.linalg.matrix_rank(M)) if M.size else 0)
    betti=sum(([len(bases[d])-ranks[d],len(bases[d])-ranks[d+1]] for d in range(5)),[])
    assert betti==[1,0,1,0,0,0,0,1,0,1]
    # Generator sphere z=P(u), b=conjugate u. Normal transition winds 0,1,1.
    angles=np.linspace(0,2*np.pi,257)
    frames=[]
    for phi in angles:
        a=np.array([1,np.exp(1j*phi)])/np.sqrt(2)
        def frame(v):
            w=np.array([-v[1].conjugate(),v[0].conjugate()])
            return np.kron(w[:,None],np.column_stack([np.r_[w.conj(),0,0],np.eye(4)[2],np.eye(4)[3]]))
        frames.append(frame(a).conj().T@frame(a*np.exp(-1j*phi)))
    F=np.array(frames)
    winding=np.rint(np.angle(np.diagonal(F[1:],axis1=1,axis2=2)/np.diagonal(F[:-1],axis1=1,axis2=2)).sum(0)/(2*np.pi)).astype(int)
    assert list(winding)==[0,1,1]
    return dict(ricci=np.diag(Ric).tolist(),betti=betti,normal_windings=winding.tolist(),
                einstein=dict(r=r,t=t,ric=float(ric(r,t)[0]),normalized_action_hessian=Hess.tolist()))
if __name__=='__main__':print(json.dumps(run(),indent=2))