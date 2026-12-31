"""Exact projected-overlap law for witness entropy under Gaussian homodyne endings."""
import json
import numpy as np
from scipy.special import xlogy
from scipy.fft import dct
rng=np.random.default_rng(35155)
def S(nu):
    n=np.maximum(np.asarray(nu)-.5,0.)
    return (xlogy(n+1,n+1)-xlogy(n,n))/np.log(2)
def formula(a,eta):
    eta=np.clip(np.asarray(eta),0,1)
    nu=.5*np.sqrt(a*(a-(a-1)*eta)/(1+(a-1)*eta))
    return S(a/2)-S(nu)
def apply(U,k,J,r):
    n=len(U); a=np.cosh(2*r); c=np.sinh(2*r)
    B=U[:,:k]; P=B[J,:]
    # joint reference + homodyne covariance in x/p block order
    Vr=a*np.eye(2*k)/2
    C=np.vstack([c*P.T/2,np.zeros((k,len(J)))])
    Vy=(np.eye(len(J))+(a-1)*P@P.T)/2
    Vc=Vr-C@np.linalg.solve(Vy,C.T)
    Om=np.block([[np.zeros((k,k)),np.eye(k)],[-np.eye(k),np.zeros((k,k))]])
    nu=np.sort(np.abs(np.linalg.eigvals(1j*Om@Vc)))[::2]
    assert min(nu)>=.5-1e-10
    eta=np.linalg.eigvalsh(P.T@P)
    loss=k*float(S(a/2))-float(S(nu).sum())
    intended=float(formula(a,eta).sum())
    assert abs(loss-intended)<1e-9
    # Renyi2 entropy loss (= Gaussian log determinant of covariance)
    renyi2=.5*(np.linalg.slogdet(Vr)[1]-np.linalg.slogdet(Vc)[1])/np.log(2)
    prediction=.5*np.log2(a*(1+(a-1)*eta)/(a-(a-1)*eta)).sum()
    assert abs(renyi2-prediction)<1e-9
    return loss,eta.tolist(),renyi2
rows=[]
for n in [6,12,24,48]:
    for k in [1,n//3,n//2]:
        for d in [1,n//3,n-1,n]:
            for r in [.2,.7,1.0]:
                U=np.linalg.qr(rng.normal(size=(n,n)))[0]
                J=rng.choice(n,d,replace=False)
                loss,eta,ren=apply(U,k,J,r)
                full=sum(v>1-1e-10 for v in eta)
                assert full>=max(0,k+d-n)
                rows.append(dict(n=n,k=k,d=d,r=r,loss=loss,expected_unavoidable=max(0,k+d-n)*float(S(np.cosh(2*r)/2)),unit_overlap_count=full,renyi2_loss=ren))
# Fourier low-frequency modes stand in for protected smooth waves.
local=[]
for n in [32,64,128,256]:
    U=dct(np.eye(n),type=2,norm='ortho',axis=0).T
    assert np.max(abs(U.T@U-np.eye(n)))<1e-12
    k=4;r=1.
    # compare one local ending, four adjacent ends, spread ends
    losses=[apply(U,k,[j],r)[0] for j in range(n)]
    a=np.cosh(2*r)
    slope=(a*a-1)/4*np.log2((a+1)/(a-1))
    local.append(dict(n=n,k=k,one_min=min(losses),one_max=max(losses),mean_one=float(np.mean(losses)),mean_times_n=n*np.mean(losses),slope_times_k=slope*k,adjacent_four=apply(U,k,list(range(4)),r)[0],spaced_four=apply(U,k,list(range(0,n,n//4)),r)[0],max_leverage=float(np.max((U[:,:k]**2).sum(1)))))
# Optimal zero loss when rows lie in the uncorrelated subspace, complete loss when fully overlap.
opt=[]
for n,k,d in [(8,3,5),(8,3,6),(16,6,14)]:
    lo,eta,_=apply(np.eye(n),k,list(range(n-d,n)),1)
    hi,_,_=apply(np.eye(n),k,list(range(d)),1)
    s=float(S(np.cosh(2)/2))
    assert abs(lo-max(0,k+d-n)*s)<1e-12
    assert abs(hi-min(d,k)*s)<1e-12
    opt.append(dict(n=n,k=k,d=d,min=lo,max=hi))
# Flagged isometric branch versus unrecorded dephasing, all logical Pauli-basis operators.
K=[np.eye(2)/np.sqrt(2),np.diag([1,-1])/np.sqrt(2)]
assert all(np.allclose(k.T@k,np.eye(2)/2) for k in K)
assert not np.allclose(K[0].T@K[1],np.eye(2)*np.trace(K[0].T@K[1])/2)
corr=[np.eye(2),np.diag([1,-1])]
for i in range(2):
    for j in range(2):
        A=np.zeros((2,2));A[i,j]=1
        assert np.allclose(sum(C@k@A@k.T@C.T for C,k in zip(corr,K)),A)
fid=sum(abs(np.trace(k))**2/4 for k in K);assert abs(fid-.5)<1e-12
print(json.dumps(dict(flagged_bell_fidelity=1.,unrecorded_bell_fidelity=fid,random_checks=len(rows),random=rows,local=local,optimum=opt),indent=2))
