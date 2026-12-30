"""Finite-mass compact photon equal-time Fisher criterion.
Run: OPENBLAS_NUM_THREADS=1 python photon.py
Finite rotor/Fock cutoffs only; proof in photon.md."""
import numpy as np
import scipy.linalg as la
import json

def check(eps,g,Omega,K,M=10,N=28):
    I=np.eye(N); J=np.eye(2*M+1)
    a=np.diag(np.sqrt(np.arange(1,N)),1)
    X=(a+a.T)/np.sqrt(2*Omega)
    Hosc=np.diag(Omega*(np.arange(N)+.5))
    e=2*np.diag(np.arange(-M,M+1))
    T=np.diag(np.ones(2*M),1)
    C=(T+T.T)/2
    B=(T-T.T)/(2j)
    E=np.kron(e,I)
    B=np.kron(B,I)
    C=np.kron(C,I)
    H=np.kron(e@e/(2*eps),I)+np.kron(J,Hosc+g*g*(X@X)/(2*eps))-g/eps*np.kron(e,X)+K*(np.eye(len(E))-C)
    En,U=la.eigh(H); psi=U[:,0]; d=En[1:]-En[0]
    v=U[:,1:].conj().T@(E@psi); w=abs(v)**2
    c=float(np.vdot(psi,C@psi).real)
    lam=4.; eff=eps+g*g/Omega**2
    m0=float(w.sum()); m1=float(d@w); mminus=float((w/d).sum())
    varB=float(np.vdot(psi,B@B@psi).real-abs(np.vdot(psi,B@psi))**2)
    assert abs(m1-K*lam*c/2)<1e-8
    assert 2*mminus<=eff+1e-7
    assert m0<=np.sqrt(K*lam*c*eff)/2+1e-7
    assert m0>=c*c/(4*(varB/lam))-1e-8
    rho=2*m0/np.sqrt(K*lam*c*eff)
    rho_actual=m0/np.sqrt(m1*mminus)
    vel=np.sqrt(K*c/eff); x=d/np.sqrt(lam)
    magnetic=w*d/m1
    tail=[]
    for eta in [.1,.25,.5,1.,2.]:
        measured=float(magnetic[abs(x/vel-1)>=eta].sum())
        bound=2*((1+eta)/eta)**2*(1-rho)
        assert measured<=bound+1e-7
        tail.append(dict(eta=eta,measured=measured,bound=bound))
    vals=[]
    for s in [.05,.2,.5,1.,3.,10.]:
        nu=s*np.sqrt(lam)
        chi=float(np.sum(2*d*w/(d*d+nu*nu)))
        lower=4*m0*m0/(K*lam*c+nu*nu*eff)
        lorentz=K*lam*c*eff/(K*lam*c+nu*nu*eff)
        assert abs(lower-rho*rho*lorentz)<1e-10
        upper=min(m0/nu,lorentz)
        assert chi+1e-8 >=lower and chi<=upper+1e-8
        vals.append(dict(s=s,chi=chi,lower=lower,upper=upper))
    return dict(eps=eps,g=g,Omega=Omega,K=K,M=M,N=N,cbar=c,m0=m0,chi0=2*mminus,sqrt_lambda_ratio=m0/np.sqrt(lam),phase_witness_lower=c*c/(4*(varB/lam)),rho=rho,rho_actual=rho_actual,velocity=vel,tails=tail,frequencies=vals)
if __name__=='__main__':
    cases=[check(1.4,.9,1.3,K) for K in [.05,.3,1.8,6.,15.]]
    cases += [check(1.,1.6,.8,K,M=8,N=32) for K in [.1,.8,3.]]
    print(json.dumps(dict(cases=cases,frequency_inequalities=sum(len(c["frequencies"]) for c in cases),max_fs_error_covered=1e-8),indent=2))