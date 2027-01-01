"""Periodic three-metric. Mean density, eps^{012}=1, Gamma[i,a,b]=Gamma^a_ib."""
import numpy as np
from itertools import permutations
E=np.zeros((3,3,3))
for i,j,k in permutations(range(3)):E[i,j,k]=(j-i)*(k-i)*(k-j)/2
def grad(x):
    n=len(x);p=np.fft.fftfreq(n,1/n)*1j
    return np.stack([np.fft.ifft(p.reshape((1,)*a+(n,)+(1,)*(x.ndim-1-a))*np.fft.fft(x,axis=a),axis=a).real for a in range(3)],axis=3)
def tr(idx,*args):return np.einsum(idx,*args,optimize=True)
def functional(g,full=False):
    inv=np.linalg.inv(g)
    d=grad(g)
    A=.5*tr('...ac,...icb->...iab',inv,d+d.swapaxes(-3,-1)-d.swapaxes(-3,-2))
    G=grad(A)
    T=tr('...iab,...jbc->...ijac',A,A)
    cs=tr('ijk,...iba,...jkab->...',E,A,G+2*T/3).mean()
    if not full:return cs
    F=G+T
    Ric=tr('...ijib->...jb',F-F.swapaxes(-4,-3))
    R=tr('...ij,...ij->...',Ric,inv)
    def curl(b):
        S=Ric-b*g*R[...,None,None]
        D=tr('...iak,...al->...ikl',A,S)
        C=tr('ikl,...klm,...mj->...ij',E,grad(S)-D-D.swapaxes(-2,-1),inv)
        return C
    return cs,curl(.25),curl(0)
def test():
    rows=[]
    for n in [12,18]:
        x,y,z=np.indices((n,)*3)*2*np.pi/n
        rng=np.random.default_rng(444)
        def f():
            F=np.stack([np.sin(x),np.sin(y+x),np.cos(y),np.sin(z),np.cos(x),np.cos(y+z),np.sin(x+z)],axis=-1)
            H=F@rng.normal(size=(7,9))
            H=H.reshape((n,n,n,3,3))
            return (H+H.swapaxes(-2,-1))*.5
        g=np.eye(3)+.023*f()
        h=f();eps=1.e-6
        cs,C,U=functional(g,True)
        fd=(functional(g+eps*h)-functional(g-eps*h))/(2*eps)
        expect=-2*tr('...ij,...ij->...',C,h).mean()
        err=lambda A:np.linalg.norm(A-A.swapaxes(-1,-2))/np.linalg.norm(A)
        rows.append([n,cs,fd,expect,err(C),err(U)])
    assert abs(fd-expect)<1e-9 and err(C)<1e-8 and err(U)>1
    return rows
if __name__=='__main__':print(test())
