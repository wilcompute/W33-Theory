"""Two-temperature-direction contrast tomography of finite Crooks work spectra."""
import numpy as np
from scipy.special import logsumexp
from itertools import product
import json
from functools import reduce
rng=np.random.default_rng(29)
# Three independent binary weight polynomials: forward magnitude has 8 root-flip ambiguities.
candidates=[]
for choice in product([0,1],repeat=3):
    p=np.array([1.])
    for a,b in zip([.2,.35,.6],choice): p=np.convolve(p,[1-a,a] if b else [a,1-a])
    candidates.append(p)
P=np.array(candidates)
t=np.linspace(0,2*np.pi,129,endpoint=False)
Z=np.exp(1j*np.outer(np.arange(4),t))
Vf=np.abs(P@Z)
assert np.max(np.abs(Vf-Vf[0]))<1e-14
def tilt(p,b,w):
    a=np.log(p)-b*w
    return np.exp(a-logsumexp(a))
def reverses(beta):return np.abs(np.array([tilt(p,beta,np.arange(4)) for p in P])@Z)
betas=np.geomspace(.02,10,80)
rows=[]
for beta in betas:
    q=reverses(beta);sep=min(np.sqrt(np.mean((q[i]-q[j])**2)) for i in range(8) for j in range(i))
    rows.append((float(beta),float(sep)))
b,sep=max(rows,key=lambda x:x[1]); Q=reverses(b)
assert sep>1e-3
controls={}
for noise in [.001,.005,.02,.05]:
    wins=0
    for i in range(8):
        for _ in range(100):
            obs=Q[i]+rng.normal(0,noise,Z.shape[1]); j=np.argmin(np.sum((Q-obs)**2,axis=1));wins+=int(i==j)
    controls[str(noise)]=wins/800
def dissipated(w,p,b):
    return (w@p+logsumexp(np.log(p)-b*w)/b)

# Physical sudden quenches, H0 and H1 noncommuting; reverse work weights computed independently.
I=np.eye(2);X=np.array([[0.,1.],[1.,0.]]);Zp=np.diag([1.,-1.])
def op(n,ops):
    arr=[I for _ in range(n)]
    for i,x in ops.items():arr[i]=x
    return reduce(np.kron,arr)
def work(n,field,beta):
    H0=-sum(op(n,{i:X})+.15*op(n,{i:Zp})+.4*op(n,{i:Zp,(i+1)%n:Zp}) for i in range(n))
    H1=H0-field*op(n,{0:Zp})
    e,u=np.linalg.eigh(H0);f,v=np.linalg.eigh(H1);overlap=(u.T@v)**2
    p0=np.exp(-beta*e-logsumexp(-beta*e));p1=np.exp(-beta*f-logsumexp(-beta*f))
    w=(f[None,:]-e[:,None]).ravel();p=(p0[:,None]*overlap).ravel();q=(p1[None,:]*overlap).ravel()
    # Exact formulas use all nonzero amplitudes. Drop numerical symmetry leakage below 1e-24 for conditioning.
    mask=(p>1e-24)&(q>1e-24);w=w[mask];p=p[mask];q=q[mask];p/=p.sum();q/=q.sum()
    assert np.max(abs(q-tilt(p,beta,w)))<1e-14
    return w,p,q
# Work-coordinate translation cancels. Recover dissipated work from the *two autocorrelation functions* analytically continued.
# f(s)=log F(is); A(s)=f(s)+f(-s); B(s)=f(s+b)+f(b-s)-2f(b).
# Use stable logsumexp of measured autocorrelation's frequency weights, not F phase.
def contrast_derivative(d,logc,s):
    a=logc-s*d;return float(-np.dot(d,np.exp(a-logsumexp(a))))
def contrast_log(d,logc,s):
    return float(logsumexp(logc-s*d))
def reconstruct(w,p,q,b,steps):
    # Construct Fourier coefficients as they would be measured by ideal contrast spectroscopy.
    d=(w[:,None]-w).ravel()
    la=(np.log(p)[:,None]+np.log(p)).ravel()
    lb=(np.log(q)[:,None]+np.log(q)).ravel()
    # recurrence derivative telescopes; summing in chunks gives moderate numerical cost.
    ss=0.
    for j in range(steps):
        ss+=contrast_derivative(d,lb,(2*j+1)*b)-contrast_derivative(d,la,2*j*b)
    d_inf=contrast_log(d,lb,(2*steps+1)*b)-contrast_log(d,la,2*steps*b)
    free_rel=d_inf/(2*b)
    return ss-free_rel,ss,free_rel
# n=3/4 noncommuting work spectra; sufficiently large imaginary tail, finite precision diagnosis.
phys=[]
for n,field,beta in [(3,1.,.8),(4,2.,1.),(4,-4.,1.4)]:
    w,p,q=work(n,field,beta)
    true=dissipated(w,p,beta)
    exact_free=-logsumexp(np.log(p)-beta*w)/beta
    result,mean_rel,free_rel=reconstruct(w,p,q,beta,600)
    phys.append(dict(n=n,field=field,beta=beta,support=len(w),true=true,estimate=result,error=result-true,mean=float(w@p),free=float(exact_free)))
    assert abs(result-true)<2e-4,(n,result,true)
# Invisibility of absolute energy shifts: no temperature contrast or reversal resolves it.
w,p,q=work(3,1,.8);d0=dissipated(w,p,.8);d1=dissipated(w+2*np.pi,p,.8)
assert abs(d1-d0)<1e-12
out=dict(ambiguousCandidates=8,maxForwardDifference=float(np.max(np.abs(Vf-Vf[0]))),optimalBeta=b,minimumRmsSeparation=sep,noisyClassification=controls,forwardReverseDissipation=[float(dissipated(np.arange(4),p,b)) for p in P],betaScan=rows,physicalThermalRings=phys,branchShiftInvariantResidual=float(abs(d1-d0)))
print(json.dumps(out,indent=2))
