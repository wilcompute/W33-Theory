"""Complex-step Hamiltonian bracket on a periodic 3D grid. No continuum variation used in the LHS."""
import json,numpy as np
def d(x,i):
    shift=lambda s:np.roll(x,-s,axis=i)
    return (8*(shift(1)-shift(-1))-(shift(2)-shift(-2)))*len(x)/(24*np.pi)
def grad(x):return np.stack([d(x,i) for i in range(3)],axis=3)
E=np.einsum
def scalar(g,inv):
    a=grad(g)
    C=.5*E('...kl,...ijl->...kij',inv,a+a.swapaxes(-3,-2)-a.transpose(0,1,2,4,5,3))
    R=E('...kkl,...lij->...ij',C,C)-E('...kjl,...lik->...ij',C,C)
    for i in range(3):
        R+=d(C[...,i,:,:],i)
        R[...,i]-=d(E('...lil->...i',C),i)
    return E('...ij,...ij->...',R,inv)
def fields(n,seed):
    rng=np.random.default_rng(seed)
    x,y,z=np.indices((n,)*3)*2*np.pi/n
    B=np.stack([np.ones_like(x),np.sin(x),np.cos(y),np.sin(z),np.sin(x+y),np.cos(y-z),np.cos(z+x),np.sin(x-y+z),np.cos(2*x-z)],-1)
    def f(*size):return B.reshape(-1,9).dot(rng.normal(size=(9,int(np.prod(size))))).reshape((n,)*3+size)/3
    a=f(3,3); b=f(3,3)
    a=np.eye(3)+.085*a
    g=a@a.swapaxes(-1,-2)
    return g,(b+b.swapaxes(-1,-2))/2,f(),f(),f(),f()
def test(n,seed):
    g,P,u,p,N,M=fields(n,seed)
    inv=np.linalg.inv(g); v=np.sqrt(np.linalg.det(g))
    tr=E('...ij,...ij->...',g,P)
    # Terms without spatial derivatives cancel identically in the antisymmetrization.
    def potential(G,U):
        I=np.linalg.inv(G)
        V=np.sqrt(np.linalg.det(G))
        return -V*scalar(G,I),.5*V*E('...i,...ij,...j->...',grad(U),I,grad(U))
    def variation(A,b):
        eps=1e-20
        dg=2*(g@P@g-b*tr[...,None,None]*g)/v[...,None,None]
        K,S=potential(g+1j*eps*A[...,None,None]*dg,u+1j*eps*A*p/v)
        return K.imag/eps,S.imag/eps
    def lhs(b):
        K,S=variation(M,b)
        L,T=variation(N,b)
        return np.mean(N*K-M*L),np.mean(N*S-M*T)
    shift=E('...ij,...j->...i',inv,N[...,None]*grad(M)-M[...,None]*grad(N))
    term=E('...ik,...kj->...ij',grad(shift),g)
    lie=E('...k,...kij->...ij',shift,grad(g))+term+term.swapaxes(-1,-2)
    gravity=np.mean(E('...ij,...ij->...',P,lie))
    matter=np.mean(p*E('...i,...i->...',shift,grad(u)))
    g0,s=lhs(0);g1,_=lhs(1)
    return [g0,g1-g0,s,gravity+matter]
def trial(n,seeds):
    rows=np.array([test(n,i) for i in seeds])
    fit,_,rank,_=np.linalg.lstsq(rows[:,1:3],rows[:,3]-rows[:,0],rcond=None)
    def error(b,c):
        return float(np.max(abs(rows[:,0]+rows[:,1]*b+rows[:,2]*c-rows[:,3])))
    return dict(n=n,b=fit[0],speed_squared=fit[1],rank=int(rank),closure=error(.5,1),unsigned=error(0,1),slow=error(.5,.7))
if __name__=='__main__':
    print(json.dumps([trial(n,range(4)) for n in [8,12,16,24,32]],indent=2))
