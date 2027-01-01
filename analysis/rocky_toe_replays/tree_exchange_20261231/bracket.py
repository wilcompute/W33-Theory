"""3+1 continuum bracket on a periodic grid. Off-shell central differences of the curvature integral."""
import numpy as np
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'vacuum_flags_20261231'))
from boundary import grad as spectral,tr
grad=spectral
def scalar(g):
    inv=np.linalg.inv(g);d=grad(g)
    A=.5*tr('...ac,...icb->...iab',inv,d+d.swapaxes(-3,-1)-d.swapaxes(-3,-2))
    R=grad(A)+tr('...iab,...jbc->...ijac',A,A)
    Ric=tr('...ijib->...jb',R-R.swapaxes(-4,-3))
    return tr('...ij,...ij->...',Ric,inv)
def run(n):
    rng=np.random.default_rng(179)
    x,y,z=np.indices((n,)*3)*2*np.pi/n
    def wave():
        modes=np.stack([np.sin(x),np.sin(y),np.sin(z),np.cos(x),np.cos(y),np.cos(z),np.sin(x+y),np.cos(y+z),np.sin(z-x)],-1)
        return modes@rng.normal(size=9)
    def sym():
        m=np.stack([wave() for _ in range(9)],-1).reshape((n,)*3+(3,3))
        return (m+m.swapaxes(-1,-2))/2
    g=np.eye(3)+.025*sym()
    p=sym();phi=wave();u=wave();N=wave();M=wave()
    root=np.sqrt(np.linalg.det(g))
    inv=np.linalg.inv(g)
    v=tr('...ij,...j->...i',inv,N[...,None]*grad(M)-M[...,None]*grad(N))
    G=grad(v)
    lie=tr('...k,...kij->...ij',v,grad(g))+G@g+g@G.swapaxes(-1,-2)
    Dg=tr('...ij,...ij->...',p,lie).mean()
    Dm=(u*tr('...i,...i->...',v,grad(phi))).mean()
    def V(h,f):
        return np.sqrt(np.linalg.det(h))*(-scalar(h)+.5*tr('...i,...ij,...j->...',grad(f),np.linalg.inv(h),grad(f)))
    def poisson(lam,c2):
        rho=lam/(3*lam-1)
        P=2*(g@p@g-rho*tr('...ij,...ij->...',p,g)[...,None,None]*g)/root[...,None,None]
        def I(e):
            def evolve(L):
                return V(g+e*L[...,None,None]*P,phi+e*c2*L*u/root)
            return np.mean(N*evolve(M)-M*evolve(N))
        def fd(e):return (I(e)-I(-e))/(2*e)
        return (4*fd(.000005)-fd(.00001))/3
    raw=poisson(1,1)
    shear=poisson(.5,1)
    wrong=poisson(1,2)
    assert abs(shear-raw)>1e-3
    if grad is spectral:assert abs(wrong-raw-Dm)<1e-6
    return [n,Dg,Dm,raw,raw-Dg-Dm,shear-raw,wrong-raw]
def test():
    a=[run(n) for n in [10,16,22]]
    assert abs(a[-1][4])<1e-7
    global grad
    def local(x):
        return np.stack([(np.roll(x,-1,i)-np.roll(x,1,i))*len(x)/(4*np.pi) for i in range(3)],axis=3)
    def sixth(x):
        def d(i,j):
            return np.roll(x,-j,i)-np.roll(x,j,i)
        return np.stack([(45*d(i,1)-9*d(i,2)+d(i,3))*len(x)/(120*np.pi) for i in range(3)],axis=3)
    try:
        grad=local
        b=[run(n) for n in [10,16,22]]
        grad=sixth
        c=[run(n) for n in [10,16,22]]
    finally: grad=spectral
    assert abs(c[-1][4])<abs(b[-1][4])
    return dict(spectral=a,local=b,sixth=c)
if __name__=='__main__':print(test())
