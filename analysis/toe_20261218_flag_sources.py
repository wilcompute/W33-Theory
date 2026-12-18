"""Evaluate all three upper triangular connection coefficients in the chamber."""
import os
from fractions import Fraction
os.environ['OPENBLAS_NUM_THREADS']='1'
from toe_20261217_chamber_galerkin import generate,ctx,pull,dagger
import json,numpy as np
from pathlib import Path
from scipy.linalg import null_space
def read(f):return json.loads(Path(__file__).with_name('toe_'+f+'.json').read_text())
def complexify(z):return np.array(z)@np.array([1,1j])
data=read('20261218_blowdown_data')
P=complexify(data['P'])
def inverse(x,U):
    # Three linear syzygies of the four cubics give the inverse blowdown.
    C=np.array(data['cubics'])
    deg=sorted(set(tuple(e+k) for e in C for k in np.eye(3,dtype=int)))
    A=np.zeros((15,3,4),complex)
    for i,e in enumerate(C):
        for j,k in enumerate(np.eye(3,dtype=int)):A[deg.index(tuple(e+k)),j]+=P[:,i]
    L=null_space(A.reshape(15,-1),rcond=1e-9).reshape(3,4,3)
    B=np.einsum('iaf,na->nfi',L,x)
    T=np.linalg.svd(B)[2][:,-1,:].conj()
    T/=T[:,:1]
    dT=np.linalg.pinv(B[:,:,1:])@(-np.einsum('iaf,nak,ni->nfk',L,U,T))
    xp=np.prod(T[:,None,:]**C,axis=2)@P.T
    lam=(xp*x.conj()).sum(1)
    err=np.linalg.norm(xp/lam[:,None]-x,axis=1)
    print('inverse error',err.max(),flush=True)
    assert err.max()<1e-6
    return T,dT,lam
def sources(x,U,y,V,variation=False):
    T,dT,lam=inverse(x,U)
    n=len(x)
    alpha=read('20261217_arrow_forms')
    top=np.zeros((n,4,4),complex)
    for e,row in zip(alpha['basis'],alpha['kernel']):
        c=np.array(list(map(Fraction,row)),float)@np.arange(1,9)
        i,j=np.repeat(np.arange(4),-1-np.array(e[4:]))
        top[:,i,j]=top[:,j,i]=c*np.prod(x**e[:4],axis=1)
    sections=complexify(data['p'])@np.arange(1,7)
    p=np.prod(T[:,None,:]**np.array(data['mon12']),axis=2)@sections.reshape(4,-1).T
    # A(xpol) = lam^2 A(x). Solve for a pointwise jet contraction.
    z=(np.linalg.pinv(top,rcond=1e-10)@p[:,:,None])[:,:,0]/lam[:,None]**2
    err=np.linalg.norm((top@z[:,:,None])[:,:,0]*lam[:,None]**2-p,axis=1)/np.maximum(1,np.linalg.norm(p,axis=1))
    print('contraction',np.quantile(err,[.5,.99,1]),flush=True)
    assert err.max()<1e-4
    rho=abs(y)**16
    rho/=rho.sum(1,keepdims=True)
    dr=8*V.conj()/y.conj()[:,:,None]
    dr=rho[:,:,None]*(dr-(dr*rho[:,:,None]).sum(1,keepdims=True))
    xy=np.c_[x,y]
    def values(terms):
        for I,e,v in terms:
            yield I,np.prod(xy**e,axis=1)*(np.array(list(map(Fraction,v)),float)@np.arange(1,9))
    a=np.zeros((n,3),complex)
    for (i,j),v in values(alpha['terms']):
        a+=v[:,None]*(rho[:,i,None]*dr[:,j]-rho[:,j,None]*dr[:,i])
    phi=np.zeros((n,4),complex)
    dp=np.zeros((n,4,3),complex)
    for j,h in enumerate(read('20261218_smooth_lift')):
        for (i,),v in values(h['psi']):
            phi[:,j]+=v*rho[:,i]
            dp[:,j]+=v[:,None]*dr[:,i]
    d=T[:,None,1:]-complexify(data['pts'])[None,:,1:]
    r=np.linalg.norm(d,axis=2)
    ix=r.argmin(1)
    d=d[np.arange(n),ix]
    r=r.min(1)
    pol=complexify(data['jet']).reshape(4,6,6).transpose(1,0,2)[ix]
    J=(pol@np.prod(d[:,None,:]**np.array(data['jetbasis']),axis=2)[:,:,None])[:,:,0]
    t=np.clip((r-.2)/.25,.001,.999)
    chi=1/(1+np.exp(np.clip(1/(1-t)-1/t,-700,700)))
    grad=(-chi*(1-chi)*(1/(1-t)**2+1/t**2)/(.5*r))[:,None]*np.einsum('ni,nik->nk',d,dT.conj())
    b=grad*(J*y).sum(1)[:,None]
    c=np.einsum('ni,nik->nk',chi[:,None]*J-z,y[:,:,None]*a[:,None,:]-dp)-grad*(J*phi).sum(1)[:,None]
    factor=(np.linalg.norm(T,axis=1)/abs(lam))**3
    base=np.stack([a,b*factor[:,None],c*factor[:,None]],1)
    if not variation:return base
    # cutoff perturbation delta chi = chi(1-chi)(2chi-1)^k, same on all six charts
    Y0=np.einsum('ni,nik->nk',J,y[:,:,None]*a[:,None,:]-dp)
    basis=[]
    for k in range(6):
        q=2*chi-1
        u=chi*(1-chi)*q**k
        v=(1-2*chi)*q**k+2*k*chi*(1-chi)*q**max(k-1,0)
        db=v[:,None]*b
        dc=u[:,None]*Y0-v[:,None]*grad*(J*phi).sum(1)[:,None]
        basis.append(np.stack([db,dc],1)*factor[:,None,None])
    return base,np.stack(basis,1)
if __name__=='__main__':
    S,W,G,w,x,y,U,V=map(np.array,zip(*generate(1000)))
    n=len(w)
    chamber=np.array(read('20261217_chamber_charges')['geometry']['chamber'])
    forms=[]
    for j,surf in enumerate([ctx['X'],ctx['Y']]):
        dirs=[-np.ones(3)]
        images=[G if j==0 else np.eye(3)-G]
        for i in (1,2):
            sign=np.sign(chamber[j*3+i]-chamber[j*3]) or 1
            c=dirs[0]+sign*np.eye(3)[i]
            dirs.append(c)
            images.append(pull(surf,c,[x,y][j],[U,V][j]))
        forms.extend(np.einsum('ij,jnab->inab',np.linalg.inv(dirs),images))
    g=np.einsum('j,jnab->nab',chamber,forms)
    a=sources(x,U,y,V)
    inv=np.linalg.inv(g)
    # dbar covector in the conjugate basis
    val=np.einsum('nki,nij,nkj->nk',a.conj(),inv,a).real
    assert np.all(val>=-1e-9)
    np.savez(Path(__file__).with_suffix('.npz'),val=val,g=g,forms=forms,x=x,U=U,y=y,V=V)
    print(np.quantile(val,[.5,.95,1],axis=0),flush=True)
