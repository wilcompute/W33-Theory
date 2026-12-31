"""Volume-uniform, finite-patch quiet-birth approximation for a harmonic graph."""
import json
import numpy as np
from scipy.linalg import eigh, svdvals

alpha=.25

def powers(K,ps):
    d,U=eigh(K)
    assert d.min()>0
    return [(U*d**p)@U.T for p in ps]

def laplacian_grid(shape):
    n=int(np.prod(shape)); L=np.zeros((n,n)); coords=np.indices(shape).reshape(len(shape),n).T
    for j,co in enumerate(coords):
        for ax in range(len(shape)):
            cp=co.copy();cp[ax]=(cp[ax]+1)%shape[ax]
            k=np.ravel_multi_index(cp,shape)
            L[j,j]+=1;L[k,k]+=1;L[j,k]-=1;L[k,j]-=1
    dist=np.sum(np.minimum(coords,np.array(shape)-coords),axis=1)
    return L,dist

def bound(a,b,kappa,R):
    q=(np.sqrt(b)-np.sqrt(a))/(np.sqrt(b)+np.sqrt(a))
    C=alpha*(b-a)*a**(alpha-1)/2
    U=b**alpha*q**(R+1)/(1-q)+C*((R+1)*q**R/(1-q)+q**(R+1)/(1-q)**2)
    # u=e_0-e_new so ||u||^2=2.
    E=8*kappa*alpha*a**(-1-alpha)*(b**alpha*q**(R+1)+U)
    eps=(b/a)**alpha*E
    logF=None if eps>=1 else .5*(eps/(1-eps))**2
    energy=None if eps>=1 else np.sqrt(b)/4*((2-eps)/(1-eps))**2*eps**2
    return q,E,eps,logF,energy

def experiment(shape,mu,omega,kappa,radii):
    L,d=laplacian_grid(shape);n=len(L)
    K0=np.zeros((n+1,n+1));K0[:n,:n]=L+mu**2*np.eye(n);K0[-1,-1]=omega**2
    u=np.zeros(n+1);u[0]=1;u[-1]=-1
    K1=K0+kappa*np.outer(u,u)
    a=min(mu*mu,omega*omega);b=max(mu**2+2*np.diag(L).max(),omega**2)+2*kappa
    K0p,K0m=powers(K0,[alpha,-alpha]); K1p,K1m=powers(K1,[alpha,-alpha]);A=K1m@K0p
    # exact inverse symplectic endpoint checked numerically
    M0=K1p@A@K0m
    assert np.max(abs(M0-np.eye(n+1)))<2e-12
    e1,H1=eigh(K1)
    rows=[]
    for R in radii:
        ids=np.r_[np.where(d<=R)[0],n]
        k0=K0[np.ix_(ids,ids)]; k1=K1[np.ix_(ids,ids)]
        aR=powers(k1,[-alpha])[0]@powers(k0,[alpha])[0]
        AR=np.eye(n+1); AR[np.ix_(ids,ids)]=aR
        BR=np.linalg.inv(AR).T
        rev=powers(k0,[-alpha])[0]@powers(k1,[alpha])[0]
        reverse_err=float(np.max(abs(rev@aR-np.eye(len(ids)))))
        symp_err=float(np.max(abs(AR@BR.T-np.eye(n+1))))
        assert max(reverse_err,symp_err)<2e-12
        delta=float(sum(svdvals(AR-A)))
        C=K1p@AR@K0m
        sig=svdvals(C)
        logf=float(np.sum(np.log1p(2*np.sinh(np.log(sig)/2)**2)))
        X=C@C.T;ev,V=eigh(X)
        # X+X^-1−2=(X−I)^2 X^-1, stable positive eval.
        pos=(ev-1)**2/ev
        half=K1p@K1p
        energy=float(.25*np.sum(pos*np.diag(V.T@half@V)))
        q,E,eps,lfcap,ecap=bound(a,b,kappa,R)
        assert delta<=E+1e-12
        if lfcap is not None:
            assert logf<=lfcap+1e-12 and energy<=ecap+1e-12
        if R<d.max():
            untouched=np.where(d>R)[0]
            Q0=K0m@K0m/2; Q1=K1m@K1m/2
            diag_old=np.diag(Q0)[untouched];diag_want=np.diag(Q1)[untouched]
            # Exact lower bound from an untouched local q marginal; near numerical precision stable.
            ratios=diag_want/diag_old
            min_logf=float(np.max(np.log1p(2*np.sinh(np.log(ratios)/4)**2)))
            assert logf+1e-14>=min_logf
        else:min_logf=0.
        rows.append(dict(R=R,patch_modes=len(ids),nuclear_error=delta,rigorous_nuclear_bound=E,
          fidelity= float(np.exp(-logf)),negative_log_fidelity=logf,rigorous_negative_log_fidelity_upper=lfcap,
          excess_energy=energy,rigorous_excess_energy_upper=ecap,untouched_negative_log_fidelity_lower=min_logf,
          reversal_residual=reverse_err,symplectic_residual=symp_err))
    return dict(shape=shape,n=n,mu=mu,omega=omega,kappa=kappa,a=a,b=b,q=q,rows=rows)

if __name__=='__main__':
    cases=[]
    for mu in [.2,.7,1.4]:
        for n in [51,101]:
            cases.append(experiment((n,),mu,1.1,.8,[0,1,2,4,8,16,24]))
    for n in [7,11]:
        cases.append(experiment((n,n),.7,1.1,.8,[0,1,2,3,4,6]))
    cases.append(experiment((5,5,5),.7,1.1,.8,[0,1,2,3,4,5]))
    # Certified radii from conservative analytic bound alone.
    cert=[]
    for mu in [.2,.7,1.4]:
        a=min(mu**2,1.1**2);b=max(mu**2+4,1.1**2)+1.6
        for target in [1e-3,1e-6,1e-12]:
            for R in range(10000):
                q,E,eps,lf,ec=bound(a,b,.8,R)
                if lf is not None and lf<=target:
                    cert.append(dict(mu=mu,target_log_infidelity=target,minimum_integer_radius_by_bound=R,q=q,certified_upper=lf));break
            else:raise RuntimeError("radius too large")
    print(json.dumps(dict(cases=cases,certificates=cert,assertions_passed=True),indent=2))
