"""Gapless finite-patch quiet birth, Dirichlet cubic acoustic graph."""
import json
import numpy as np
from scipy.linalg import eigh, svdvals
from scipy.sparse import diags, eye, kron
from scipy.sparse.linalg import spsolve

alpha=.25

def eigpow(K,p):
    v,U=eigh(K,check_finite=False)
    assert v.min()>0
    return (U*v**p)@U.T

def make(L,d):
    # L odd, old Dirichlet box [-L//2,L//2]^d; outside sites pinned to zero.
    h=diags([-np.ones(L-1),2*np.ones(L),-np.ones(L-1)],[-1,0,1])
    n=L**d;K=h
    for j in range(1,d): K=kron(K,eye(L))+kron(eye(L**j),h)
    co=np.indices((L,)*d).reshape(d,n).T-L//2
    dist=np.abs(co).sum(axis=1)
    o=int(np.argmin(dist));assert dist[o]==0
    return K.tocsr(),dist,o

def finite(L,d,Rvals,kappa=.8,omega=1.1):
    K,dist,o=make(L,d);n=K.shape[0]
    K0=np.zeros((n+1,n+1));K0[:n,:n]=K.toarray();K0[-1,-1]=omega**2
    u=np.zeros(n+1);u[o]=1;u[-1]=-1
    K1=K0+kappa*np.outer(u,u)
    vals,U=eigh(K0,check_finite=False);v1,V1=eigh(K1,check_finite=False)
    K0p=(U*vals**alpha)@U.T; K0m=(U*vals**(-alpha))@U.T
    K1p=(V1*v1**alpha)@V1.T
    A=((V1*v1**(-alpha))@V1.T)@K0p
    assert np.max(abs(K1p@A@K0m-np.eye(n+1)))<2e-12
    rows=[]
    for R in Rvals:
        ids=np.r_[np.where(dist<=R)[0],n]
        k0=K0[np.ix_(ids,ids)];k1=K1[np.ix_(ids,ids)]
        b0=eigpow(k0,alpha);b1=eigpow(k1,-alpha)
        patch=b1@b0
        # Use rank-|patch| update C=K1^alpha K0^-alpha + K1p[:,ids] (patch-I) K0m[ids,:].
        C=K1p@K0m+K1p[:,ids]@(patch-np.eye(len(ids)))@K0m[ids,:]
        sd=svdvals(C-np.eye(n+1),check_finite=False)
        err=float(sd.sum())
        sig=svdvals(C,check_finite=False)
        neglog=float(np.sum(np.log1p(2*np.sinh(np.log(sig)/2)**2)))
        X=C@C.T;ev,W=eigh(X,check_finite=False)
        # energy = 1/4 Tr[K1^1/2 (X+X^-1−2I)]
        half=K1p@K1p
        energy=float(.25*np.sum((ev-1)**2/ev*np.diag(W.T@half@W)))
        # Exact singular-value bound if observed eps<1. This numeric eps isn't analytic certificate constant.
        if err<1:
            assert neglog<=.5*(err/(1-err))**2+1e-12
            assert energy<=np.sqrt(v1[-1])/4*((2-err)/(1-err))**2*err**2+1e-12
        reverse=eigpow(k0,-alpha)@eigpow(k1,alpha)
        reverse_error=float(np.max(abs(reverse@patch-np.eye(len(ids)))))
        assert reverse_error<1e-12
        rows.append(dict(R=R,patch_modes=len(ids),normalized_nuclear_error=err,negative_log_fidelity=neglog,energy=energy,reverse_residual=reverse_error))
    return dict(L=L,dimension=d,modes=n+1,smallest_squared_frequency=float(vals[0]),rows=rows)

def resolvent_power_checks():
    # Exact local rank-one identity, and uniform shape norms at lower and higher t.
    d=3;L=11;K,dist,o=make(L,d);n=K.shape[0]
    rvals=[]
    for t in [1e-4,1e-3,1e-2,.1,1.,10.]:
        f=np.zeros(n);f[o]=1
        v=spsolve(K+t*eye(n),f)
        # independent newborn component u_new=-1
        V0norm=float(np.sqrt(np.linalg.norm(v)**2+(1.1**2+t)**-2))
        denom=1+.8*(v[o]+1/(1.1**2+t))
        row=dict(t=t,R0_anchor_norm=V0norm,R1_anchor_norm=V0norm/denom,R0_point=v[o],patches=[])
        for R in [1,2,3,4,5]:
            ids=np.where(dist<=R)[0];Kp=K[ids,:][:,ids]
            vp=np.zeros(n);vp[ids]=spsolve(Kp+t*eye(len(ids)),f[ids])
            # killed-walk domination, each old point nonnegative and below full kernel
            assert np.min(vp)>=-1e-14 and np.min(v-vp)>=-1e-12
            row['patches'].append(dict(R=R,l2_delta=float(np.linalg.norm(v-vp)),l1_delta=float(np.sum(v-vp)),anchor_delta=float(v[o]-vp[o])))
        rvals.append(row)
    return rvals

if __name__=='__main__':
    cases=[finite(L,3,[0,1,2,3,4,5]) for L in [5,7,9]]
    # 2D numerical comparator only; gapless theorem is specifically proved for d=3.
    cases.append(finite(17,2,[0,1,2,3,4,6,8]))
    print(json.dumps(dict(cases=cases,rank_one_checks=resolvent_power_checks(),assertions_passed=True),indent=2))
