#!/usr/bin/env python3
"""Single-copy polynomial UV repair and exact gauge-cycle spectral-flow test."""
import itertools as it
import json, math
import numpy as np
from scipy.linalg import eigvalsh
from scipy.special import betaln
from numpy.polynomial.legendre import leggauss
from decimal import Decimal as Dec, localcontext, ROUND_CEILING

def hopf(p):
    n=(p+3)//2; m=2*p+4
    t,w=leggauss(n); t=(1+t)/2; w=w/2
    f,g=np.meshgrid(2*np.pi*np.arange(m)/m,2*np.pi*np.arange(m)/m,indexing='ij')
    v=np.array([np.stack([np.sqrt(z)*np.cos(f),np.sqrt(z)*np.sin(f),
          np.sqrt(1-z)*np.cos(g),np.sqrt(1-z)*np.sin(g)],axis=-1) for z in t]).reshape(-1,4)
    return v,np.repeat(w/m**2,m*m)

def rho(v):
    a,b,c,d=v.T
    return np.stack([a-1j*d,-c-1j*b,c-1j*b,a+1j*d],axis=-1).reshape(-1,2,2)

def lams(p,lmax=None):
    out=[1.]
    for l in range(p if lmax is None else lmax):
        out.append(out[-1]*(p-l)/(p+l+3))
    return np.array(out+[0.])

def exact_params(p):
    # log precision avoids cancellation in W_L for very large p.
    with localcontext() as ctx:
        ctx.prec=80
        pD=Dec(p); L=max(1,min(p-1,int(p**.125)))
        lam=[Dec(1)]
        for l in range(L+2):lam.append(lam[-1]*(pD-l)/(pD+l+3))
        W=[(pD+3)*(1+lam[1]-lam[l]-lam[l+1])/2 for l in range(L+2)]
        T=(W[L]*W[L+1]).sqrt()
        m=int((6*(pD+3).ln()/(W[L+1]/W[L]).ln()).to_integral_value(rounding=ROUND_CEILING))
        low_log=Dec(m)*(W[L]/T).ln(); high_log=Dec(m)*(W[L+1]/T).ln()
        assert low_log<=-3*(pD+3).ln()+Dec('1e-60') and high_log>=3*(pD+3).ln()-Dec('1e-60')
        # explicit operator truncation tolerance, via conservative exponential bound.
        # delta=min(pi,sqrt(16*(m+10)*log(p+3)/p)); if cap active, no truncation.
        delta=min(math.pi,math.sqrt(16*(m+10)*math.log(p+3)/p))
        radius=min(math.pi,m*delta)
        log_uv=float(Dec(m)*((pD+Dec('1.5'))/T).ln()/Dec(10).ln())
        return dict(p=p,L=L,m=m,T=float(T),W_L=float(W[L]),W_next=float(W[L+1]),
              low_R_log10=float(low_log/Dec(10).ln()),high_R_log10=float(high_log/Dec(10).ln()),
              uv_norm_log10=log_uv,delta=delta,range_upper=radius,raw_range=m*delta)

def finite(p):
    v,w=hopf(p);N=len(v);x=np.clip(v@v.T,-1,1)
    norm=np.exp(betaln(p+1.5,1.5)-betaln(1.5,1.5))
    A=np.sqrt(w[:,None]*w[None,:])*((1+x)/2)**p/norm
    U=rho(v)
    K=np.kron(A,np.eye(2))
    blocks=np.einsum('nai,maj->nmij',U.conj(),U)
    B=(A[:,:,None,None]*blocks).transpose(0,2,1,3).reshape(2*N,2*N)
    D=(p+3)*(K-B)/2 # sign choice: constant spinor positive
    W=(p+3)/2*((1+p/(p+3))*np.eye(2*N)-K-B)
    pars=exact_params(p); T=pars['T'];m=pars['m'];L=pars['L']
    R=np.linalg.matrix_power(W/T,m)
    H=(D+R); H=(H+H.conj().T)/2
    lam=lams(p); Wbranch=(p+3)/2*(1+lam[1]-lam[:-1]-lam[1:])
    E=(p+3)/2*(lam[:-1]-lam[1:])
    r=(Wbranch/T)**m
    null=2*N-2*sum((l+1)*(l+2) for l in range(p+1)); nullE=((p+1.5)/T)**m
    expected=np.sort(np.r_[np.concatenate([np.repeat([e+t,-e+t],(l+1)*(l+2)) for l,(e,t) in enumerate(zip(E,r))]),np.full(null,nullE)])
    actual=eigvalsh(H)
    specerr=np.max(abs(actual-expected));relerr=specerr/max(1.,abs(expected).max())
    assert relerr<1e-10
    low_actual=actual[abs(actual)<(p+3)]
    low_target=expected[abs(expected)<(p+3)]
    lowerr=np.max(abs(low_actual-low_target));assert lowerr<5e-5
    # isospin block diagonal U.  Exact winding gauge endpoints.
    h0=np.kron(H,np.eye(2))
    iso=np.einsum('ab,ncd->nacbd',np.eye(2),U).reshape(N,4,4)
    h1=(np.einsum('nai,namb,mbj->nimj',iso.conj(),h0.reshape(N,4,N,4),iso,optimize=True)).reshape(4*N,4*N)
    sing=np.array([0.,1.,-1.,0.])/np.sqrt(2)
    psi=np.kron(np.sqrt(w),sing)
    # exact isolated known eigenvector; all complement flow must compensate
    singerr0=np.linalg.norm(h0@psi-1.5*psi);singerr1=np.linalg.norm(h1@psi+1.5*psi)
    assert max(singerr0,singerr1)<5e-5
    hs=[]
    for s in [0.,.1,.25,.4,.49,.5,.51,.6,.75,.9,1.]:
        M=(1-s)*h0+s*h1
        err=np.linalg.norm(M@psi-(1.5-3*s)*psi)
        assert err<5e-5
        ev=eigvalsh(M)
        neg=int(sum(ev<-1e-6));zero=int(sum(abs(ev)<=1e-6))
        known_negative=int(s>.5)
        nearest=ev[np.argsort(abs(ev))[:6]].tolist()
        hs.append(dict(s=s,negative=neg,zero=zero,known_branch=1.5-3*s,
                       other_negative=neg-known_negative,near_zero=nearest[:2],singlet_residual=float(err)))
    assert hs[0]['negative']==hs[-1]['negative'] and hs[-1]['other_negative']==hs[0]['other_negative']-1
    return dict(parameters=pars,sites=N,spin_modes=2*N,with_isospin_modes=4*N,
      max_absolute_spectrum_error=float(specerr),max_relative_spectrum_error=float(relerr),
      low_spectrum_error=float(lowerr),uv_norm=float(abs(expected).max()),null_modes=null,
      low_signed_energies=low_actual.tolist(),endpoint_negative_count=hs[0]['negative'],
      compensating_upward_crossings_net=hs[0]['other_negative']-hs[-1]['other_negative'],flow=hs)

def continuum_controls():
    sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1,-1]);pa=[sx,sy,sz]
    rows=[]
    for j2 in range(13):
        d=j2+1;j=j2/2;m=np.arange(-j,j+1);p=np.zeros((d,d))
        for i,k in enumerate(m[:-1]):p[i+1,i]=np.sqrt((j-k)*(j+k+1))
        J=[(p+p.T)/2,(p-p.T)/(2*1j),np.diag(m)]
        h0=1.5*np.eye(4*d)+sum(2*np.kron(np.kron(x,y),np.eye(2)) for x,y in zip(J,pa))
        V=sum(np.kron(np.eye(d),np.kron(y,y)) for y in pa)
        err=0.; counts=[]
        for s in np.linspace(0,1,17):
            actual=eigvalsh(h0+s*V)
            if j2==0:expected=np.sort([1.5-3*s]+[1.5+s]*3)
            else:
                mat=np.array([[1.5-3*s,2*np.sqrt(j*(j+1))],[2*np.sqrt(j*(j+1)),-.5+s]])
                expected=np.sort(np.r_[np.repeat(1.5+2*j+s,j2+3),np.repeat(-2*j-.5+s,max(0,j2-1)),np.repeat(eigvalsh(mat),j2+1)])
                assert np.linalg.det(mat)<0
            err=max(err,np.max(abs(actual-expected)))
            counts.append(int(sum(actual<-1e-8)))
        assert err<2e-13
        if j2>0:assert len(set(counts))==1
        rows.append(dict(j=j,dimension=4*d,checks=17,max_spectrum_error=float(err),negative_start=counts[0],negative_end=counts[-1],negative_at_mid=counts[8]))
    return rows
if __name__=='__main__':
    out=dict(finite=[finite(p) for p in [2,3]],parametric=[exact_params(p) for p in [64,256,4096,65536,10**6,10**8,10**10,10**12,10**16]],continuum=continuum_controls())
    print(json.dumps(out,separators=(',',':')))
