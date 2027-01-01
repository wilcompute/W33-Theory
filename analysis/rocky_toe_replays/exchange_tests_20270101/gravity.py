"""Off-shell ADM bracket test in three spatial directions and a flat spin-two stencil."""
import numpy as np,json
from pathlib import Path
from itertools import product
from numpy import einsum as E
def bracket(n):
    x,y,z=np.meshgrid(*([np.arange(n)*2*np.pi/n]*3),indexing='ij')
    def grad(a):
        ds=[]
        for j in range(3):
            k=np.fft.fftfreq(n)*n
            k[n//2]=0
            ds.append(np.fft.ifft(np.fft.fft(a,axis=j)*(1j*k).reshape((1,)*j+(n,)+(1,)*(a.ndim-j-1)),axis=j).real)
        return np.stack(ds,axis=3)
    rng=np.random.default_rng(711)
    def tensor():
        X=sum(f[...,None,None]*rng.normal(size=(3,3)) for f in [np.cos(x),np.sin(y),np.sin(z),np.cos(x+y),np.sin(x+z),np.cos(y-z)])
        return (X+X.swapaxes(-1,-2))/2
    g=np.eye(3)+.048*tensor()
    p=tensor() # contravariant density
    assert np.linalg.eigvalsh(g).min()>0
    gi=np.linalg.inv(g)
    dg=grad(g)
    Gamma=.5*E('...kl,...ijl->...kij',gi,dg+dg.swapaxes(3,4)-np.moveaxis(dg,3,5))
    N=1+np.cos(x)+.7*np.sin(y+z)
    M=np.sin(x+y)+np.cos(z)+np.cos(2*x-z)
    dN,dM=grad(N),grad(M)
    def h(f):
        return grad(grad(f))-E('...kij,...k->...ij',Gamma,grad(f))
    H=N[...,None,None]*h(M)-M[...,None,None]*h(N)
    tr=E('...ij,...ij->...',p,g)
    a=2*E('...ij,...ij->...',p,H).mean()
    b=2*(tr*E('...ij,...ij->...',gi,H)).mean()
    v=E('...ij,...j->...i',gi,N[...,None]*dM-M[...,None]*dN)
    K=E('...ik,...kj->...ij',grad(v),g)
    lie=E('...k,...kij->...ij',v,dg)+K+K.swapaxes(-1,-2)
    rhs=E('...ij,...ij->...',p,lie).mean()
    # scalar momentum and gradient brackets
    phi=np.sin(x+y-z)+np.cos(z)
    momentum=np.cos(x)+np.sin(y-z)
    root=np.sqrt(np.linalg.det(g))
    flux=root[...,None]*E('...ij,...j->...i',gi,grad(phi))
    def div(f): return np.trace(grad(f),axis1=-1,axis2=-2)
    mat=(momentum/root*(N*div(M[...,None]*flux)-M*div(N[...,None]*flux))).mean()
    target=(momentum*E('...i,...i->...',v,grad(phi))).mean()
    return [n,float(a),float(rhs),float(abs(a-rhs)),float(abs(a-.2*b-rhs)),float(target),float(abs(mat-target))]
def stencil(n):
    I=np.eye(3)
    zero=0
    for k in product(range(n),repeat=3):
        if not any(k): continue
        q=2*np.sin(np.pi*np.array(k)/n)
        zero+=int(np.linalg.norm(np.sin(2*np.pi*np.array(k)/n))<1e-10)
        P=I-np.outer(q,q)/(q@q)
        TT=(E('ik,jl->ijkl',P,P)+E('il,jk->ijkl',P,P)-E('ij,kl->ijkl',P,P)).reshape(9,9)/2
        assert np.allclose(TT@TT,TT) and np.isclose(np.trace(TT),2)
        assert np.allclose(TT@I.flatten(),0)
        for v in I:
            assert np.allclose(TT@np.outer(q,v).flatten(),0)
        # on TT the linear spatial Einstein operator is q^2/2
        for h in TT.reshape(9,3,3):
            r=((q@q)*h-np.outer(q,q@h)-np.outer(h@q,q)+np.outer(q,q)*np.trace(h))/2
            assert np.allclose(r-np.trace(r)*I/2,(q@q)*h/2)
    return dict(nonzero=n**3-1,central_extra_zeros=zero)
data=dict(bracket=[bracket(n) for n in [8,12,20,32]],modes=stencil(8))
print(data)
z=data['bracket'][-1]
assert z[3]<1e-9 and z[4]>.001 and abs(z[5])>1e-5 and z[6]<1e-9
Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
