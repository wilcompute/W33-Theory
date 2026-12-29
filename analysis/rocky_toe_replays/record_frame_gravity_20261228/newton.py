"""Measure weak static response using a Hessian of the exchange-derived action."""
from nonlinear import terms_at
from ports import lift,moments,construct
import numpy as np,json
def test(n):
    axes=(n,n,n)
    x,y,z=np.indices(axes)*2*np.pi/n
    f=(np.cos(x+2*y-z)*np.sqrt(2)).reshape(-1,1)
    def grad(A):
        a=A.reshape(*axes,4,4)
        return np.stack([np.zeros_like(A)]+[
            ((np.roll(a,-1,i)-np.roll(a,1,i))*n/(4*np.pi)).reshape(A.shape) for i in range(3)],2)
    def action(a,b):
        U=a*f
        V=b*f
        # static densitized conductances, positive reflection partner
        w=np.empty((*U.shape,16))
        w[...,0]=np.exp(-U-3*V)-.36
        w[...,1:4]=np.exp(U-V)[...,None]-.36
        w[...,4:]=.06
        s=np.zeros_like(w)
        s[...,0]=.4
        g=lift(*moments(construct(w,s)))
        eta=np.array([-1,1,1,1])
        E=np.eye(4)*np.sqrt(np.diagonal(g,axis1=-2,axis2=-1)*eta)[...,None,:]
        return np.array([-.25,-.5,1])@terms_at(E,eta,grad)
    h=.0001
    A=2*action(h,0)/h**2
    B=2*action(0,h)/h**2
    C=(action(h,h)-action(h,-h))/(2*h*h)
    H=np.array([[A,C],[C,B]])
    # Matter term -rho*U. Unit source coefficient in the mode f.
    k2=sum((np.sin(2*np.pi*i/n)*n/(2*np.pi))**2 for i in (1,2,-1))
    ans=[]
    for coefficient in [.5,1.,2.]:
        phi,psi=np.linalg.solve(H*coefficient,[1.,0.])
        G=-k2*phi/(4*np.pi)
        assert abs(16*np.pi*coefficient*G-1)<1e-6 and abs(psi/phi-1)<1e-6
        ans.append(dict(coefficient=coefficient,G=G,slip=psi/phi))
    return dict(n=n,hessian=H.tolist(),k_squared=k2,results=ans)
if __name__=='__main__':print(json.dumps([test(n) for n in (8,16,24)],indent=2))
