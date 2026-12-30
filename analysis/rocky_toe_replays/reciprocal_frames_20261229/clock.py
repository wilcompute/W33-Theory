"""Exact mobile-rate clock density eigenmodes and finite-contrast Laplace-response bounds.
Run: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python clock.py
"""
import itertools
import json
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import spsolve, eigsh

def label_configs(values):
    return sorted(set(itertools.permutations(values)))
def slopes(n):
    return [tuple(int(i in p) for i in range(n)) for p in itertools.combinations(range(n),n//2)]
def lap(dim,edges):
    a,b,r=map(np.asarray,zip(*edges));a=a.astype(int);b=b.astype(int)
    d=np.bincount(a,weights=r,minlength=dim)+np.bincount(b,weights=r,minlength=dim)
    return sp.diags(d)+sp.coo_matrix((-r,(a,b)),shape=(dim,dim))+sp.coo_matrix((-r,(b,a)),shape=(dim,dim))
def build(values,g,T):
    n=len(values);R=label_configs(values);S=slopes(n);ridx={r:i for i,r in enumerate(R)};sidx={s:i for i,s in enumerate(S)}
    m=len(S);dim=len(R)*m;edges=[]
    for i,r in enumerate(R):
        for j,s in enumerate(S):
            for k in range(n):
                if s[k-1]==0 and s[k]==1:
                    t=list(s);t[k-1],t[k]=1,0
                    edges.append((i*m+j,i*m+sidx[tuple(t)],r[k]))
                if r[k-1]<r[k]:
                    t=list(r);t[k-1],t[k]=r[k],r[k-1]
                    edges.append((i*m+j,ridx[tuple(t)]*m+j,g))
    H=lap(dim,edges).tocsr()
    RA=np.array(R);SA=np.array(S)
    p=1/(n*T); h=n/np.sum(1/(np.array(values)+g))
    f=p*(1-h/(RA+g));b=np.cumsum(f,axis=1);b-=b.mean(axis=1,keepdims=True)
    chi=(b@(SA-.5).T).flatten()
    B=(p*RA@(SA-np.roll(SA,1,axis=1)).T).flatten()
    assert np.max(abs(H@chi-B))<3e-14
    var=np.var(1-h/(np.array(values)+g))
    direct=np.mean(values)/(2*(n-1)*T*T)
    k0=(h-g)/(2*(n-1)*T*T)
    assert abs(direct-2*np.mean(B*chi)-k0)<2e-14
    return H,RA,SA,chi,B,var,direct,k0

def bounds(n,T,g,values,var,z):
    lam=4*np.sin(np.pi*np.arange(1,n)/n)**2
    aa=[min(values)+g,max(values)+g]
    fac=var/(2*(n-1)**2*T*T)
    return [float(fac*np.sum(z*a/(a*lam+z))) for a in aa]

def check(values,g,T):
    n=len(values);H,R,S,chi,B,v,d,k0=build(values,g,T);dim=H.shape[0];m=len(S)
    lam=4*np.sin(np.pi*np.arange(1,n)/n)**2
    # Every nonconstant label observable has an exact density plane wave.
    res=[];norm=[]
    for q in sorted(set(values))[:-1]:
        obs=(R==q).astype(float);obs-=obs.mean(axis=0)
        for j,la in enumerate(lam,1):
            phase=np.exp(2j*np.pi*j*np.arange(n)/n)/np.sqrt(n)
            vec=np.repeat(obs@phase,m)
            nv=np.linalg.norm(vec)
            assert nv>0
            res.append(float(np.linalg.norm(H@vec-g*la*vec)/nv))
            norm.append(nv)
    maxres=max(res);assert maxres<1e-12
    metric=float(np.mean(chi**2))
    metric_exact=v*(n+1)/(48*(n-1)*T*T)
    assert abs(metric-metric_exact)<1e-13
    # Independent eigensolver for gap restricted to anchor-invariant sector.
    eig=np.sort(eigsh(H,k=3,which='SA',tol=1e-11,return_eigenvectors=False))
    gap=float(eig[1]);low=min(g,min(values))*lam[0];high=min(g,np.mean(values))*lam[0]
    assert gap>=low-1e-9 and gap<=high+1e-9
    if g<=min(values):assert abs(gap-g*lam[0])<1e-9
    tests=[]; matsubara=[]
    for z in [1e-3,.01,.1,1.,10.]:
        x=spsolve((H+z*sp.eye(dim)).tocsc(),B)
        delta=2*np.mean(B*(chi-x))
        low,high=bounds(n,T,g,values,v,z)
        assert low-1e-11<=delta<=high+1e-11,(delta,low,high)
        # Same number from op-monotone positive form; avoids subtracting close responses.
        y=spsolve((H+z*sp.eye(dim)).tocsc(),chi)
        alt=2*z*np.mean(chi*(chi-z*y))
        assert abs(delta-alt)<1e-12
        tests.append([z,float(delta),low,high,float(np.max(abs((H+z*sp.eye(dim))@x-B)))])
        # The Fourier transform of the even Euclidean correlator is the
        # conventional imaginary-frequency response, not the one-sided Laplace form.
        y=spsolve((H+1j*z*sp.eye(dim)).tocsc(),B)
        dm=2*np.mean(B*(chi-y.real))
        scale=4*(max(values)+g)/(min(values)+g)
        low_m=max(0.,(scale*bounds(n,T,g,values,v,z/scale)[0]-high)/(scale-1))
        high_m=2*high
        assert low_m-1e-11<=dm<=high_m+1e-11
        matsubara.append([z,float(dm),low_m,high_m,float(scale)])
    return dict(values=values,g=g,T=T,dim=dim,rate_modes=len(res),mode_residual=maxres,fidelity_metric=metric,fidelity_metric_exact=metric_exact,gap=gap,gap_lower=float(min(g,min(values))*lam[0]),gap_upper=float(min(g,np.mean(values))*lam[0]),variance=float(v),curvature=k0,poisson_residual=float(np.max(abs(H@chi-B))),rows=tests,matsubara=matsubara)

def continuum():
    out=[]
    # Deterministic sum on arbitrarily large rings; no full many-body ED is claimed.
    values=[.2,1.];g=.35;v=np.var(1-2/sum(1/(np.array(values)+g))/(np.array(values)+g))
    for n in (64,512,4096,32768):
        for z in (.01,.001,.0001):
            lower,upper=bounds(n,1,g,values,v,z)
            al,au=min(values)+g,max(values)+g
            lim=[v/2*a*np.sqrt(z/(z+4*a)) for a in (al,au)]
            out.append([n,z,n*lower,n*upper,*lim])
    # Definite finite-discrete to closed integral convergence and square-root asymptote.
    assert max(abs(x-y) for row in out if row[0]==32768 for x,y in zip(row[2:4],row[4:]))<1e-5
    return out

if __name__=='__main__':
    cases=[([.2,.2,1.,1.],.1,1),([.2,.2,1.,1.],.8,2),([.15,.15,1.,1.,1.,1.],.0001,1),([.15,.15,1.,1.,1.,1.],1.,1),([.2,.2,.55,.55,1.,1.],.1,2),([.2,.2,.55,.55,1.,1.],.7,1),([.2,.2,1.,1.,1.,1.,1.,1.],.3,1)]
    print(json.dumps(dict(cases=[check(*c) for c in cases],continuum=continuum()),indent=2))
