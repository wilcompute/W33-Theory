"""Finite-number condensate autonomous recharge; numerical full Fock and binomial checks.
Run python prep.py. All work energies are conserved exactly (assigned integer N).
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import gammaln, betaln
from scipy.stats import binom
from itertools import product
from math import sqrt,pi
import json

def chain(D,Omega):
    k=np.arange(D)
    return Omega*np.sqrt((k+1)*(D-k))
def ideal(D,theta):
    k=np.arange(D+1)
    coeff=np.exp(.5*(gammaln(D+1)-gammaln(k+1)-gammaln(D-k+1)))
    return coeff*(-1j*np.sin(theta))**k*np.cos(theta)**(D-k)

# No battery hopping: exact decomposition by local occupied number m.
def calculate(n,M,D,fracs,keep=False):
    Omega=1/max(D+1,sqrt(n*D)); t=chain(D,Omega); g=t[0]/sqrt(M/n)
    mu=M/n; p=binom.pmf(np.arange(M+1),M,1/n)
    assert abs(g*sqrt(M)-t[0]*sqrt(n))<1e-10 and np.max(t)<=1 and g*sqrt(M)<=1+1e-12
    pr=np.array(fracs); times=pi*pr/Omega; exact=np.array([ideal(D,pi*f) for f in pr])
    # binomial exact up to ignored probability <1e-14 at large M
    lo=max(0,int(binom.ppf(1e-15,M,1/n))); hi=min(M,int(binom.ppf(1-1e-15,M,1/n)))
    weights=p[lo:hi+1]
    missing=1-weights.sum(); assert abs(missing)<1e-12
    charge=np.zeros(len(pr)); overlap=np.zeros(len(pr),complex); end=np.zeros(len(pr))
    for m in range(lo,hi+1):
        tp=t.copy();tp[0]=g*sqrt(m)
        ev,W=eigh_tridiagonal(np.zeros(D+1),tp)
        a=(np.exp(-1j*times[:,None]*ev)*W[0][None,:])@W.T
        assert np.max(abs(np.sum(abs(a)**2,axis=1)-1))<1e-11
        charge+=p[m]*np.sum(abs(a[:,1:])**2,axis=1)
        end+=p[m]*abs(a[:,-1])**2
        overlap+=p[m]*(np.conj(exact[:,0])*a[:,0]+sqrt(m/mu)*np.sum(np.conj(exact[:,1:])*a[:,1:],axis=1))
    # Norm squared of difference (due to missing tail, approx) equals 2-2Re overlap.
    err=np.sqrt(np.maximum(0,2-2*overlap.real)); bounds=np.sqrt((n-1)/M)*(1-np.cos(pi*pr)**D)
    # exact integral 1−|cos θ|^D before midpoint, then 1+|cos θ|^D
    bounds=np.sqrt((n-1)/M)*(1-np.sign(np.cos(pi*pr))*abs(np.cos(pi*pr))**D)
    assert np.max(err-bounds)<1e-7
    return dict(n=n,M=M,D=D,g=g,Omega=Omega,max_local_norm=float(max(g*sqrt(M),np.max(t))),tail_omission=float(max(0,missing)),rows=[dict(frac=float(f),charge=float(q),end=float(e),ideal_charge=float(1-abs(v[0])**2),joint_fidelity=float(abs(o)**2),norm_error=float(r),bound=float(b)) for f,q,e,v,o,r,b in zip(pr,charge,end,exact,overlap,err,bounds)])

def occ(n,M):
    if n==1: return [(M,)]
    return [(m,)+x for m in range(M+1) for x in occ(n-1,M-m)]
def cond(b,n,M):
    b=np.array(b);return np.exp(.5*(gammaln(M+1)-np.sum(gammaln(b+1),axis=1)-M*np.log(n)))
def lap(b,n,M,kappa):
    i={x:j for j,x in enumerate(b)}; L=np.eye(len(b))*2*kappa*M
    for a,o in enumerate(b):
        for x in range(n):
            for y in [(x+1)%n,(x-1)%n]:
                if o[x]:
                    l=list(o);l[x]-=1;l[y]+=1
                    L[i[tuple(l)],a]-=kappa*sqrt(o[x]*(o[y]+1))
    assert np.max(abs(L-L.T))<1e-12
    return L
def full(n,M,D,kappa):
    b0,b1=occ(n,M),occ(n,M-1); B0,B1=len(b0),len(b1); ind={x:j for j,x in enumerate(b1)}
    Omega=1/max(D+1,sqrt(n*D)); t=chain(D,Omega);g=t[0]/sqrt(M/n)
    V0,V1=cond(b0,n,M),cond(b1,n,M-1)
    L0,L1=lap(b0,n,M,kappa),lap(b1,n,M-1,kappa)
    assert np.linalg.norm(L0@V0)<1e-10 and np.linalg.norm(L1@V1)<1e-10
    H=np.zeros((B0+D*B1,B0+D*B1)); H[:B0,:B0]=L0
    for layer in range(D):
        s=B0+layer*B1; H[s:s+B1,s:s+B1]=L1
        if layer:
            r=s-B1;H[r:s,s:s+B1]=H[s:s+B1,r:s]=np.eye(B1)*t[layer]
    A=np.zeros((B1,B0))
    for j,o in enumerate(b0):
        if o[0]:
            l=list(o);l[0]-=1;A[ind[tuple(l)],j]=g*sqrt(o[0])
    H[B0:B0+B1,:B0]=A;H[:B0,B0:B0+B1]=A.T
    assert np.max(abs(A@V0-t[0]*V1))<1e-12
    leakage=np.linalg.norm(A.T@V1-t[0]*V0)
    assert abs(leakage-g*sqrt(1-1/n))<1e-12
    # Embed projected history into microscopic Fock basis, verify exactly single leakage column.
    W=np.zeros((len(H),D+1));W[:B0,0]=V0
    for l in range(D): W[B0+l*B1:B0+(l+1)*B1,l+1]=V1
    QHP=H@W-W@(W.T@H@W)
    assert np.max(abs(QHP[:,[0]+list(range(2,D+1))]))<1e-10
    ev,U=np.linalg.eigh(H); rows=[]
    for frac in [.1,.25,.5,.75,.9,1]:
        exact=W@ideal(D,frac*pi)
        v=U@(np.exp(-1j*ev*frac*pi/Omega)*(U.T@W[:,0]))
        err=np.linalg.norm(v-exact)
        bound=sqrt((n-1)/M)*(1-np.sign(np.cos(pi*frac))*abs(np.cos(pi*frac))**D)
        assert err<=bound+1e-8
        rows.append(dict(frac=frac,err=float(err),bound=float(bound),charge=float(np.sum(abs(v[B0:])**2)),fidelity=float(abs(np.vdot(exact,v))**2)))
    return dict(n=n,M=M,D=D,kappa=kappa,dimension=len(H),leakage=float(leakage),residual=float(np.linalg.norm(QHP[:,1])-leakage),rows=rows)
cases=[]
for n,M,D in [(3,6,8),(3,64,32),(7,64,32),(7,256,32),(7,256,128),(7,1024,32),(7,1024,128),(7,1024,256),(7,4096,32)]:
    cases.append(calculate(n,M,D,[.1,.2,.35,.5,.65,.8,.9,1]))
fullrows=[full(n,M,D,k) for n,M,D in [(3,4,6),(3,6,8),(4,4,6)] for k in [0,.25,4]]
# Prefix recharge multi-stage error: edge k into k+1. Integral factor for all first period.
def factor(D,k):
    j=k+1
    return sqrt(j*(D-k))*np.exp(.5*(gammaln(D+1)-gammaln(j+1)-gammaln(D-j+1))+betaln((j+1)/2,(D-j+1)/2))
fac=[dict(D=D,k=k,factor=float(factor(D,k))) for D in [16,64,256,1024,4096] for k in [0,1,3,7,15] if k<D]
assert all(abs(x['factor']-2)<1e-8 for x in fac if x['k']==0)

# First-order charge coherence on a general fixed-M reservoir, and exact dephasing control.
rng=np.random.default_rng(604)
def resource(n,M):
    b0,b1=occ(n,M),occ(n,M-1);ind={x:j for j,x in enumerate(b1)}
    A=np.zeros((n,len(b1),len(b0)))
    for i,j in product(range(n),range(len(b0))):
        o=b0[j]
        if o[i]:
            l=list(o);l[i]-=1;A[i,ind[tuple(l)],j]=sqrt(o[i])
    AW=sum(A)/sqrt(n)
    rel=np.concatenate([A[i]-A[0] for i in range(1,n)],axis=0)
    assert np.linalg.matrix_rank(rel,tol=1e-9)==len(b0)-1
    v=cond(b0,n,M);assert np.max(abs(rel@v))<1e-12
    results=[]
    for label,B in [('condensate',v),('random',rng.normal(size=len(b0))+1j*rng.normal(size=len(b0)))]+([('local_number',np.eye(len(b0))[b0.index((M//n,)*n)])] if M%n==0 else []):
        B=B/np.linalg.norm(B);Y=np.einsum('ijk,k->ij',A,B)
        density=Y@Y.conj().T/M
        fid=float(np.sum(density).real/n);fraction=float(np.linalg.norm(AW@B)**2/M)
        assert abs(fid-fraction)<1e-12 and abs(np.trace(density)-1)<1e-12
        if label=='local_number':assert abs(fid-1/n)<1e-12
        if label=='condensate':assert abs(fid-1)<1e-12
        results.append(dict(label=label,fidelity=fid,condensate_fraction=fraction))
    return dict(n=n,M=M,dim=len(b0),relative_nullity=1,results=results)
resource_rows=[resource(n,M) for n,M in [(3,3),(3,6),(4,4),(4,8),(5,5),(7,3)]]
print(json.dumps(dict(binomial=cases,full_fock=fullrows,prefix_factors=fac,resource=resource_rows),separators=(',',':')))
