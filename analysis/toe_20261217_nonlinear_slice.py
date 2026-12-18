"""Curvature interactions on FCC and a separate CMC conformal Einstein constraint solve."""
from pathlib import Path
import numpy as np
from scipy.sparse.linalg import cg,LinearOperator
import json
from toe_20261217_local_adm import local,E,T,f

def solve(N,discrete):
    # Integer grid of side N, coordinates periodic over 2 pi.
    # FCC steps (+-1,+-1,0) and permutations; N odd for connectedness.
    q=np.fft.fftfreq(N,1/N)
    x,y,z=np.meshgrid(q,q,q,indexing='ij',sparse=True)
    dx=2*np.pi/N
    if discrete:
        a,b,c=[np.cos(dx*j) for j in (x,y,z)]
        symbol=(3-a*b-b*c-c*a)/dx**2
    else:symbol=x*x+y*y+z*z
    assert (symbol==0).sum()==1
    def op(u,s):return np.fft.ifftn(np.fft.fftn(u)*s).real
    a,b,c=[np.cos(dx*j)*w for j,w in zip((x,y,z),(1,.7,.4))]
    source=((a-b)**2+(b-c)**2+(c-a)**2)/2
    # TT seed e diag(b-c,c-a,a-b)/sqrt(2), tau=e sqrt(3 mean(source)/2)
    mean=source.mean()
    rows=[]
    for amp in [.5,1.,2.]:
        u=np.ones_like(source)
        for i in range(16):
            res=8*op(u-1,symbol)+amp**2*(mean*u**5-source*u**(-7))
            err=np.max(abs(res))
            if err<1e-10:break
            diag=amp**2*(5*mean*u**4+7*source*u**(-8))
            def H(v):
                w=v.reshape(u.shape)
                return (8*op(w,symbol)+diag*w).ravel()
            def pre(v):return op(v.reshape(u.shape),1/(8*symbol+diag.mean())).ravel()
            shape=(u.size,u.size)
            du,info=cg(LinearOperator(shape,H),-res.ravel(),M=LinearOperator(shape,pre),rtol=1e-12)
            assert info==0
            u+=du.reshape(u.shape)
            assert u.min()>0
        assert err<1e-10
        rows.append(dict(N=N,discrete=discrete,amplitude=amp,residual=err,steps=i,
                         tau=amp*np.sqrt(1.5*mean),min=u.min(),max=u.max(),volume=(u**6).mean(),
                         origin=u[0,0,0],integrated_balance=(source*u**(-7)-mean*u**5).mean()))
    return rows

def wave():
    for i in range(3):
        e=np.eye(3)
        h=f(np.diag(e[(i+1)%3]-e[(i+2)%3]))
        for v in [.07,.34,1.5]:
            _,_,_,s,C,D,_,V=local(e[i]*v)
            assert np.allclose(D@h,0) and np.allclose(C.conj()@h,0) and np.allclose(V@h,s*h)
    # Primitive cell torus. Q=Vh, U=tr Q^3/3 + (tr Q^2)^2/4.
    rng=np.random.default_rng(72)
    n=5
    modes=np.indices((n,n,n)).reshape(3,-1).T*2*np.pi/n
    symbols=[local(np.linalg.solve(T[1:]-T[0],v)) for v in modes]
    a,d,m,s,C,D,K,V=[np.stack(t) for t in zip(*symbols)]
    def fft(x):return np.fft.fftn(x.reshape(n,n,n,-1),axes=(0,1,2)).reshape(n**3,-1)
    def inv(x):return np.fft.ifftn(x.reshape(n,n,n,-1),axes=(0,1,2)).reshape(n**3,-1).real
    mul=lambda B,v:np.einsum('nij,nj->ni',B,v)
    def interaction(h):
        Q=np.einsum('na,aij->nij',inv(mul(V,h)),E)
        R=Q@Q
        r=np.trace(R,axis1=1,axis2=2)
        terms=[np.trace(R@Q,axis1=1,axis2=2).sum()/3,r@r/4]
        return np.array(terms),[mul(V,fft(np.einsum('aij,nij->na',E,X))) for X in [R,r[:,None,None]*Q]]
    h=fft(rng.normal(size=(n**3,6)))
    w=fft(rng.normal(size=(n**3,6)))
    gauge=mul(D.conj().transpose(0,2,1),fft(rng.normal(size=(n**3,3))))
    val,grad=interaction(h)
    shift=max(abs(val-interaction(h+gauge)[0]))
    divergence=max(abs(mul(D,x)).max() for x in grad)
    fd=(interaction(h+1e-5*w)[0]-interaction(h-1e-5*w)[0])/2e-5
    err=max(abs(fd-[np.vdot(inv(x),inv(w)).real for x in grad]))
    assert max(shift,divergence)<1e-9 and err<1e-6
    return dict(terms=val.tolist(),gauge_error=shift,divergence=divergence,gradient_error=err)
if __name__=='__main__':
    out=dict(interaction=wave(),rows=[])
    print(out,flush=True)
    for N in [11,21,41,61]:
        for d in (True,False):
            rows=solve(N,d)
            print(rows[-1],flush=True)
            out['rows']+=rows
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
