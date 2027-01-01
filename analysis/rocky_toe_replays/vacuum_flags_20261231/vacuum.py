"""No masses or mixing targets enter this module."""
import numpy as np
from itertools import permutations,product
w=np.exp(2j*np.pi/3)
i=np.arange(3)
Z=np.diag(w**i)
X=np.roll(np.eye(3),1,axis=0)
B=np.array([np.eye(3)]+[w**((p*i[:,None]**2+i[:,None]*i)%3)/np.sqrt(3) for p in range(3)])
vac=np.vstack([b.T for b in B[2:]])
def Y(h):
    a,b,c=h
    return np.array([[9*a,c,b],[c,9*b,a],[b,a,9*c]])
def test():
    for j,k in product(range(4),repeat=2):
        assert np.allclose(abs(B[j].conj().T@B[k])**2,np.eye(3) if j==k else 1/3)
    rng=np.random.default_rng(30)
    A=731
    Dmax=(A*A+81*9+27*A)/27
    # det = (A w^p - 27)/(3 sqrt(3)), hence abs^2=(A^2+27^2+27 A)/27
    # B=163+(r^4-3r^2+2r)P-(r^2+2r)|z|^2
    Bmax=163+(9**4-3*81+18)/3
    coef=A*A/18-324-18*A*1.5
    assert coef>0
    def check(h):
        p=abs(h)**2;u=p-1/3
        v=np.roll(h,-1)*np.roll(h,1).conj()
        z=v.sum()
        a,b,c=h
        W=a*a*(b*c).conjugate()+b*b*(a*c).conjugate()+c*c*(a*b).conjugate()
        # pair products of cyclic v
        assert abs(2*W.real-(abs(z)**2-np.vdot(v,v).real))<1e-9
        s=np.linalg.svd(Y(h),compute_uv=False)**2
        b2=sum(s*np.roll(s,1))
        assert np.isclose(b2,163+(9**4-3*81+18)*np.vdot(v,v).real-99*abs(z)**2)
        assert Dmax-np.prod(s)>=coef*(u@u)-1.e-7
        assert b2<=Bmax+1e-8
        assert np.isclose(sum(sum(abs(b.conj().T@h)**4) for b in B),2)
        return b2,np.prod(s)
    for h in vac: assert np.allclose(check(h),[Bmax,Dmax])
    for h in rng.normal(size=(2000,3))+1j*rng.normal(size=(2000,3)):check(h/np.linalg.norm(h))
    # phase orbit and clock
    for h in vac:
        U=np.stack([np.linalg.matrix_power(Z,k)@h for k in range(3)],axis=1)
        assert np.allclose(U.conj().T@U,np.eye(3))
        rho=U@np.diag([81,9,1])@U.conj().T/91
        assert np.allclose(rho,(8*np.outer(h,h.conj())+Z@rho@Z.conj().T)/9)
    return dict(Bmax=Bmax,Dmax=Dmax,coefficient=coef,squared_spectrum=(np.linalg.svd(Y(vac[0]),compute_uv=False)**2).tolist())
if __name__=='__main__':print(test())
