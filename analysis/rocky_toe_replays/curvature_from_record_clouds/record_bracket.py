"""Vary curvature entirely through product qubit records on a torus. No input metric or Ricci routine."""
import sys,json,numpy as np
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'volume_pointer_closure'))
from bracket import fields
E=np.einsum
ij=np.triu_indices(3)
def d(x,i):
    n=len(x)
    assert n%2
    a=np.arange(n)
    j=a[:,None]-a[None,:]
    D=.5*(-1.)**j/np.sin(np.pi*(j+np.eye(n))/n)
    np.fill_diagonal(D,0.)
    return np.moveaxis(np.tensordot(D,np.moveaxis(x,i,0),axes=1),0,i)
def grad(x):return np.stack([d(x,i) for i in range(3)],axis=3)
def records(n,amp):
    x=np.moveaxis(np.indices((n,)*3),0,-1)*2*np.pi/n
    K=np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]])
    ph=x@K.T
    th=.94+amp*np.sin(np.roll(ph,1,axis=-1)+.63*np.arange(6))
    return .5*np.stack([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)],axis=-1)
def geometry(y,normal=False):
    T=grad(y)
    g=E('...ika,...jka->...ij',T,T)
    inv=np.linalg.inv(g)
    H=grad(T)
    conn=E('...ijka,...lka->...ijl',H,T)@inv[...,None,:,:]
    B=H-E('...ijl,...lka->...ijka',conn,T)
    tr=E('...ij,...ijka->...ka',inv,B)
    up=E('...pi,...ijka,...jq->...pqka',inv,B,inv,optimize=True)
    R=E('...ka,...ka->...',tr,tr)-E('...ijka,...ijka->...',B,up)
    if not normal:return -np.sqrt(np.linalg.det(g))*R
    # Project each second fundamental form onto the allowed tangent plane of its own sphere.
    C=B-4*E('...ijka,...ka->...ijk',B,y)[...,None]*y[...,None,None,:,:]
    L=C[...,ij[0],ij[1],:,:].reshape(len(y),len(y),len(y),6,18)
    return g,R,L
def trial(n,seed=7,amp=.033):
    y=records(n,amp)
    g,R,L=geometry(y,True)
    inv=np.linalg.inv(g)
    v=np.sqrt(np.linalg.det(g))
    S=L@L.swapaxes(-1,-2)
    minimum=float(np.sqrt(np.linalg.eigvalsh(S).min()))
    lift=-.5*L.swapaxes(-1,-2)@np.linalg.inv(S)
    _,P,_,_,N,M=fields(n,seed)
    def response(b):
        dg=2*(g@P@g-b*E('...ij,...ij->...',g,P)[...,None,None]*g)/v[...,None,None]
        Z=E('...ai,...i->...a',lift,dg[...,ij[0],ij[1]]).reshape(y.shape)
        def variation(A):
            eps=1e-16
            return geometry(y+1j*eps*A[...,None,None]*Z).imag/eps
        return float(np.mean(N*variation(M)-M*variation(N)))
    W=E('...ij,...j->...i',inv,N[...,None]*grad(M)-M[...,None]*grad(N))
    term=grad(W)@g
    lie=E('...k,...kij->...ij',W,grad(g))+term+term.swapaxes(-1,-2)
    rhs=float(np.mean(E('...ij,...ij->...',P,lie)))
    correct=response(.5)
    wrong=response(0)
    return dict(zero=wrong,half=correct,n=n,seed=seed,minimum=minimum,Rmax=float(np.max(abs(R))),rhs=rhs,
                residual=abs(correct-rhs),unsigned=abs(wrong-rhs),fit=.5*(rhs-wrong)/(correct-wrong))
if __name__=='__main__':
    print(json.dumps([trial(n) for n in [7,9,13,17,21]],indent=2))
