"""Five invariant 650 scalar self-RG and gauge/portal sources on weight blocks."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from fractions import Fraction
from pathlib import Path
from toe_20261201_pure650_hessian_remote import W,H,F,G
R=Path(__file__).resolve().parent.parent
N=27
groups={}
for i in range(N):
    for j in range(N):groups.setdefault(tuple(W[i]-W[j]),[]).append((i,j))
blocks=[]
for w,p in groups.items():
    i,j=np.array(p).T
    A=F[:,i,j].T;U,s,_=np.linalg.svd(np.c_[A.real,A.imag],full_matrices=True)
    Q=U[:,sum(s>1e-9):]
    blocks.append((i,j,Q))
assert sum(Q.shape[1] for i,j,Q in blocks)==650
zero=next(Q for i,j,Q in blocks if np.all(i==j))
def B(S,T):return np.einsum('aij,ik,jl,bkl->ab',H,S,T,H,optimize=True)
def invariants(S):
    R=S@S;A=B(S,S)
    return np.array([np.trace(R)**2,np.trace(R@R),np.trace(B(R,R)),np.trace(A@A),np.sum(A*R)]).real
def calculate(s,check=False):
    b=np.einsum('aij,i,j->a',H**2,s,s)
    u=np.einsum('ait,t->i',H**2,s*s)
    dB=2*np.einsum('ait,bjt,t->ijab',H,H,s,optimize=True)
    norm=s@s
    traces=np.zeros((5,5));direct=np.zeros(5)
    rng=np.random.default_rng(123);X=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));X=(X+X.conj().T)/2
    X-=np.einsum('a,aij->ij',np.einsum('aij,ij->a',F.conj(),X),F);X/=np.linalg.norm(X)
    for i,j,Q in blocks:
        k,l=j,i
        ii=i[:,None];jj=j[:,None];kk=k[None,:];ll=l[None,:]
        V=H[:,ii,kk];Z=H[:,jj,ll]
        rev=np.eye(len(i));diag=(ii==jj)*(kk==ll)
        c=np.einsum('aij,aij->ij',V,Z)
        h1=8*s[ii]*s[kk]*diag+4*norm*rev
        h2=4*(s[ii]**2+s[ii]*s[jj]+s[jj]**2)*rev
        h3=2*(s[ii]+s[jj])*(s[kk]+s[ll])*c+2*(u[ii]+u[jj])*rev
        h4=2*np.einsum('iab,jba->ij',dB[i,j],dB[k,l])+4*np.einsum('a,aij,aij->ij',b,V,Z)
        h5=2*np.einsum('a,aij,aij->ij',s*s,V,Z)+(s[kk]+s[ll])*dB[ii,jj,kk,ll]+(s[ii]+s[jj])*dB[kk,ll,ii,jj]+(b[ii]+b[jj])*rev
        hs=np.array([h1,h2,h3,h4,h5])
        assert np.max(abs(hs-hs.transpose(0,2,1)))<1e-9
        P=Q.T@hs@Q;traces+=np.einsum('aij,bji->ab',P,P)/2
        if check:direct+=np.einsum('i,aij,j->a',X[i,j],hs,X[k,l]).real
    S=np.diag(s);values=invariants(S)
    if check:
        e=1e-4;fd=(invariants(S+e*X)+invariants(S-e*X)-2*values)/e**2
        assert np.max(abs(fd-direct))<1e-5,(fd,direct)
    # Canonical gauge generators T27=3, previous G has trace norm6.
    comm=G*(s[None,None,:]-s[None,:,None])/np.sqrt(2)
    gaugeGram=np.einsum('aij,bij->ab',comm.conj(),comm).real
    gauge=1.5*np.sum(gaugeGram**2)
    # Two complex 27 scalar fields with portal lambda||S H_x^dagger||^2.
    portal=2*np.sum(np.einsum('ait,t->a',H**2,s*s)**2)
    return values,np.r_[traces.ravel(),gauge,portal]
rng=np.random.default_rng(20261201);V=[];Y=[]
for n in range(32):
    s=zero@rng.normal(size=zero.shape[1]);s/=np.linalg.norm(s)
    v,y=calculate(s,n==0);V.append(v);Y.append(y)
V=np.array(V);Y=np.array(Y)
coef=np.linalg.lstsq(V[:16],Y[:16],rcond=None)[0]
err=float(np.max(abs(V[16:]@coef-Y[16:])))
assert err<1e-8,err
rat=np.array([[float(Fraction(float(v)).limit_denominator(100000)) for v in row] for row in coef])
assert np.max(abs(V@rat-Y))<1e-7
res=dict(rank=int(np.linalg.matrix_rank(V)),holdout_error=err,rational_error=float(np.max(abs(V@rat-Y))),scalar_beta=rat[:,:25].reshape(5,5,5).tolist(),gauge_source=rat[:,25].tolist(),portal_source=rat[:,26].tolist(),rational_scalar=[[[str(Fraction(float(v)).limit_denominator(100000)) for v in row] for row in M] for M in rat[:,:25].reshape(5,5,5)])
print(json.dumps({k:v for k,v in res.items() if k!='rational_scalar'}),flush=True)
(R/'data'/'toe_20261201_650_scalar_beta_basis.json').write_text(json.dumps(res,indent=2)+'\n')
