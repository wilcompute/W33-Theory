"""Matched representatives of both Ext arrows, actual zero character."""
from pathlib import Path
import json
import numpy as np
from toe_20261211_tianyau_exact_cyclotomic_yoneda import (A,AS,BS,VB,K,ar,mm,rr,null,inv,pairs,pencils,pts,xpol,mons,jetbasis,GB,QB,eye,rank)
def run():
    def text(v):return [[str(K.to_sympy(x)) for x in r] for r in v]
    d=json.loads(Path(__file__).with_name('toe_20261217_arrow_forms.json').read_text())
    basis=[]
    for e in d['basis']:
        k=tuple(i for i,b in enumerate(e[:4]) for _ in range(b))
        j=tuple(i for i,b in enumerate(e[4:]) for _ in range(-1-b))
        basis.append(10*pairs.index(j)+pairs.index(k))
    a0=ar(np.zeros((100,8),dtype=int))
    from sympy import Rational
    a0[basis,:]=np.array([[K.from_sympy(Rational(t)) for t in r] for r in d['kernel']],dtype=object)
    L=A[:,AS[0]]
    pv=rr(L.T)[1]
    J=mm(inv(L[pv]),a0[pv])
    assert rank(J)==8 and not np.any(mm(L,J)-a0)
    V=pencils[0,0]
    H=np.array([mm(J.T,v) for v in V])
    alpha=ar(np.arange(1,9))
    M=np.array([mm(alpha[None,:],h)[0] for h in H])
    kernel=null(M)[0]
    assert not np.any(mm(M,kernel))
    # Choose a kernel vector with maximum nonzero support after canonical lift.
    jets=mm(VB,mm(BS[0],kernel))
    assert not np.any(mm(GB-eye(24),mm(QB,jets)))
    b=ar(np.arange(1,kernel.shape[1]+1))[:,None]
    lift=mm(jets,b)
    assert np.any(mm(QB,lift))
    # Canonical jet lifts need not be invariant before passing to the quotient.
    from toe_20261211_tianyau_exact_cyclotomic_yoneda import Gb
    lift=(lift+mm(Gb,lift)+mm(Gb,mm(Gb,lift)))*K.from_sympy(Rational(1,3))
    assert not np.any(mm(Gb,lift)-lift) and not np.any(mm(QB,lift)-mm(BS[0],mm(kernel,b)))
    tocomplex=np.vectorize(lambda x:complex(K.to_sympy(x).evalf()))
    pts0=tocomplex(np.array(pts,dtype=object))[:,1:]
    P=tocomplex(xpol)
    pol=tocomplex(lift).reshape(4,6,6)
    # Compact bump chi transitioning between .2 and .45 in affine coordinates.
    # The derivative is supported off all exceptional curves.
    def form(u,y):
        r=np.linalg.norm(u-pts0,axis=1)
        a=r.argmin()
        if r[a]<=.2 or r[a]>=.45:return np.zeros(2,complex)
        w=u-pts0[a]
        t=(r[a]-.2)/.25
        chi=1/(1+np.exp(1/(1-t)-1/t))
        grad=-chi*(1-chi)*(1/(1-t)**2+1/t**2)*w/(.5*r[a])
        jet=np.array([w[0]**i*w[1]**j for i,j in jetbasis(3)])
        return grad*(y@pol[:,a,:]@jet)
    assert np.min(np.linalg.norm(pts0[:,None]-pts0[None,:],axis=2)+np.eye(6)*9)>.9
    rng=np.random.default_rng(123)
    residual=[]
    norms=[]
    for point in pts0:
        for _ in range(24):
            z=rng.normal(size=2)+1j*rng.normal(size=2)
            u=point+.33*z/np.linalg.norm(z)
            x=P@np.array([np.prod(np.r_[1,u]**e) for e in mons(3)])
            row=(x*np.arange(1,5))[[0,1,3,2]]
            _,_,Vh=np.linalg.svd(row[None,:])
            v,w=Vh.conj().T[:,1:3].T
            roots=np.roots([sum(w**3),3*sum(w*w*v),3*sum(v*v*w),sum(v**3)])
            y=v+roots[0]*w
            y/=np.linalg.norm(y)
            assert abs(row@y)<1e-8 and abs(sum(y**3))<1e-8
            f=lambda h:form(u+h,y)
            eps=1e-5
            grad=np.array([((f(e)-f(-e))+1j*(f(1j*e)-f(-1j*e)))/(4*eps) for e in eps*np.eye(2)])
            norms.append(np.linalg.norm(f(np.zeros(2))))
            residual.append(abs(grad[0,1]-grad[1,0])/max(1,np.linalg.norm(grad)))
    print('kernel',kernel.shape,'curl',max(residual),'norm',max(norms))
    assert max(norms)>0 and max(residual)<1e-5
    return dict(frame=text(J),alpha=list(range(1,9)),obstruction=text(M),kernel=text(kernel),
                beta=text(mm(kernel,b)),lift=text(lift),samples=len(norms),max_norm=max(norms),max_curl=max(residual))
if __name__=='__main__':
    Path(__file__).with_suffix('.json').write_text(json.dumps(run(),indent=2)+'\n')
