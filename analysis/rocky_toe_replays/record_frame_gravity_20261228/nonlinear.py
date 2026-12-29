"""Vary the coframe action in ten directions and compare to independent metric curvature."""
from clock import harmonic
from bonds import response
import numpy as np,json
from itertools import combinations,combinations_with_replacement
from numpy import einsum as e
I=range(4)
tr=lambda x:x.swapaxes(-1,-2)
inv=np.linalg.inv
det=np.linalg.det

def recover(K):
    # Decompose into four axis and twelve face-diagonal conductances.
    eye=np.eye(4)
    L=0
    for i,j in combinations(I,2):
        for sign in [-1,1]:
            r=eye[i]+sign*eye[j]
            w=.10+sign*K[...,i,j]/2
            assert w.min()>0
            L=L+response(np.sqrt(w))[...,None,None]*np.outer(r,r)
    for i in I:
        w=K[...,i,i]-.60
        assert w.min()>0
        L+=response(np.sqrt(w))[...,None,None]*np.outer(eye[i],eye[i])
    return np.sqrt(det(L))[...,None,None]*inv(L)

def frame(g,eta):
    # analytic LDL factor with prescribed pivot signs, including complex steps
    E=np.zeros_like(g)
    for a in I:
        v=g[...,a,:]/np.sqrt(eta[a]*g[...,a,a])[...,None]*eta[a]
        E[...,a,:]=v
        g=g-eta[a]*e('...i,...j->...ij',v,v)
    return E

def terms_at(F,eta,grad,local=False):
    A=grad(F)
    T=e('...ra,...man->...rmn',inv(F),A-A.swapaxes(-3,-1))
    metric=tr(F)@np.diag(eta)@F
    W=inv(metric)
    low=e('...ir,...rjk->...ijk',metric,T)
    up=e('...jm,...kn,...imn->...ijk',W,W,T,optimize=True)
    v=e('...iij->...j',T)
    reduce=(lambda a:a.sum(axis=1)) if local else np.mean
    return np.array([reduce(det(F)*z) for z in (
        e('...ijk,...ijk->...',low,up),e('...ijk,...kji->...',low,up),
        e('...i,...ij,...j->...',v,W,v))])

def einstein_at(g,d,grad):
    U=inv(g)
    dg=grad(g)
    C=.5*e('...al,...ijl->...aij',U,dg+dg.swapaxes(-3,-2)-np.moveaxis(dg,-3,-1))
    t=e('...iik->...k',C)
    Ric=sum(d(C[...,i,:,:],i) for i in I)-grad(t)
    Ric+=e('...k,...kij->...ij',t,C)-e('...kil,...ljk->...ij',C,C)
    R=e('...ij,...ij->...',U,Ric)
    Einstein=U@((Ric+tr(Ric))*.5-.5*g*R[...,None,None])@U
    return R,Einstein

def experiment(n,sign):
    x,y=np.indices((n,n))*2*np.pi/n
    eta=np.array([sign,1,1,1])
    h=2*np.pi/n
    def d(a,i):
        if i>1:return np.zeros_like(a)
        return (np.roll(a,-1,i)-np.roll(a,1,i))/(2*h)
    def grad(a):return np.stack([d(a,i) for i in I],axis=2)
    rng=np.random.default_rng(2801)
    basis=[np.sin(x),np.cos(y),np.sin(x+y),np.cos(2*x-y),np.sin(2*y)]
    K=np.eye(4)+sum(z[...,None,None]*(M+M.T)*.012 for z,M in zip(basis,rng.normal(size=(5,4,4))))
    G=recover(K)
    assert np.max(abs(G-np.sqrt(det(K))[...,None,None]*inv(K)))<1e-7
    K=inv(G)*np.sqrt(det(G))[...,None,None]
    # A clock winding on a torus. Its differential is single-valued.
    theta=harmonic(K,[1.,0.,0.,0.])
    norm=e('...i,...ij,...j->...',theta,inv(G),theta)
    g=G+(sign-1)*e('...i,...j->...ij',theta,theta)/norm[...,None,None]
    U=inv(g)
    vol=np.sqrt(sign*det(g))
    E=frame(g,eta)
    assert np.max(abs(tr(E)@np.diag(eta)@E-g))<1.e-12
    def terms(F):return terms_at(F,eta,grad)
    def rotation(i,j,a):
        r=np.broadcast_to(np.eye(4),g.shape).copy()
        boost=eta[i]!=eta[j]
        r[...,i,i]=r[...,j,j]=(np.cosh if boost else np.cos)(a)
        r[...,i,j]=(np.sinh if boost else np.sin)(a)
        r[...,j,i]=-eta[i]*eta[j]*r[...,i,j]
        return r
    O=rotation(0,2,.29*np.sin(x+y))@rotation(1,2,.22*np.cos(y))@rotation(0,1,.2*np.sin(x))
    # Independent Levi-Civita path
    R,Einstein=einstein_at(g,d,grad)
    weights=np.array([-.25,-.5,1])
    baseline=terms(E)
    rotated=terms(O@E)
    variations=[]
    for i,j in combinations_with_replacement(I,2):
        B=np.zeros_like(g)
        f=sum(b*z for b,z in zip(rng.normal(size=5),basis))
        B[...,i,j]=B[...,j,i]=f
        z=1e-20
        derivative=weights@terms(O@frame(g+1j*z*B,eta)).imag/z
        target=-np.mean(vol*e('...ij,...ij->...',Einstein,B))
        variations.append([derivative,target])
    a,b=np.array(variations).T
    return dict(n=n,sign=sign,EH=np.mean(vol*R),records=weights@baseline,
                rotated=weights@rotated,positive_control=rotated[0]-baseline[0],
                ten_relative=np.linalg.norm(a-b)/np.linalg.norm(b),variations=variations)
if __name__=='__main__':
    rows=[]
    for sign in [1,-1]:
        block=[experiment(n,sign) for n in (12,24,48,96)]
        assert block[-1]['ten_relative']<.01
        rows+=block
    print(json.dumps(rows,indent=2))
