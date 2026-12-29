"""Symmetric record vacancy selector: product and exact quantum ground sectors, DPP orientation."""
import numpy as np,itertools,json,math
from fractions import Fraction as F
from pathlib import Path
from scipy.linalg import eigh
rng=np.random.default_rng(20261229)
def partition(m,limit,cap=None):
    if m==0:yield ()
    elif limit:
        for k in range(min(m,cap or m),0,-1):
            for rest in partition(m-k,limit-1,k):yield (k,)+rest
def content(p):return sum(j-i for i,row in enumerate(p) for j in range(row))
def multiplicity_check(d):
    n=d*(d+1)//2
    a=F(3,2*d*(d+2));mu=2*a*n-F(1,2)
    # min product m=N in known attainable frame, lower bound a*m²−m/2−mu*m
    product_gap=a
    quant=[]
    for m in range(n+2):
        expected=-m*(m-1)//2 if m<=n else -n*(n-1)//2+1
        # exhaustive partition census through N=28 (not d=23, which has vast partition count)
        if n<=28:assert min(content(p) for p in partition(m,n))==expected
        quant.append(F(expected)-mu*m)
    assert quant.index(min(quant))==n
    return dict(d=d,N=n,mu=str(mu),product_count_gap=str(product_gap),quantum_sector_gap=str(quant[n+1]-quant[n]),product_energy_lower=str(-a*n*n),quantum_energy=str(quant[n]))
def symvec(v):
    d=len(v);return np.array([v[i]*v[j]*(1 if i==j else np.sqrt(2)) for i in range(d) for j in range(i,d)])
def whiten(v):
    d=len(v);q=symvec(v);e=symvec(np.ones(d)) # replace offdiag
    tr=np.array([1 if i==j else 0 for i in range(d) for j in range(i,d)])/np.sqrt(d)
    parallel=tr*np.dot(tr,q)
    return np.sqrt(d)*parallel+np.sqrt(d*(d+2)/2)*(q-parallel)
def sample(d,det):
    n=d*(d+1)//2;vs=[];basis=[];attempt=0
    for k in range(n):
        while True:
            x=rng.normal(size=d);x/=np.linalg.norm(x);attempt+=1
            u=whiten(x)
            v=u-np.asarray(basis).T@(np.asarray(basis)@u) if basis else u
            norm=np.dot(v,v)
            if not det or rng.random()<max(0,norm/n):
                vs.append(x);basis.append(v/np.sqrt(norm));break
    vv=np.asarray(vs);u=np.array([whiten(x) for x in vv])
    gram=u@u.T
    detratio=max(0,np.linalg.det(gram/n));over=(vv@vv.T)**2
    vals=over[np.triu_indices(n,1)]
    return [detratio,np.mean(vals),np.mean(vals**2),np.sqrt(np.mean((vals-1/(d+2))**2)),attempt]
def empirical(d):
    n=d*(d+1)//2
    data={}
    for det in [False,True]:
        a=np.array([sample(d,det) for _ in range(3000)])
        data[str(det)]=dict(means=a.mean(axis=0).tolist(),medians=np.median(a,axis=0).tolist(),fraction_det_gt_01=float(np.mean(a[:,0]>.1)),fraction_det_gt_05=float(np.mean(a[:,0]>.5)))
    def m(k):
        z=F(1)
        for i in range(k):z*=F(2*i+1,d+2*i)
        return z
    def pair(k):
        return (n*n*m(k)-F(d*d,4)*((d+2)**2*m(k+2)-2*(d+2)*m(k+1)+m(k)))/(n*(n-1))
    for k in [1,2]:assert abs(data['True']['means'][k]-float(pair(k)))<.015
    return dict(d=d,exact_pair_mean=str(pair(1)),exact_pair_square_mean=str(pair(2)),samples=data)
# Check exact finite spin exchange spectra by explicit d=2 N=3 occupied sectors, up to m=4.
def actual_spectrum(N,m):
    states=list(itertools.product(range(N),repeat=m));idx={s:i for i,s in enumerate(states)};H=np.zeros((len(states),len(states)))
    for v,s in enumerate(states):
        for i,j in itertools.combinations(range(m),2):
            x=list(s);x[i],x[j]=x[j],x[i];H[idx[tuple(x)],v]+=1
    eg=float(np.linalg.eigvalsh(H)[0])
    exact=-m*(m-1)//2 if m<=N else -N*(N-1)//2+1
    assert abs(eg-exact)<1e-10
    return eg
# DPP normalized kernel values and maximizer in d=2,3
f=(1+np.sqrt(5))/2
lines2=np.array([[1,0],[.5,np.sqrt(3)/2],[-.5,np.sqrt(3)/2]])
lines3=np.array([(0,1,f),(0,1,-f),(1,f,0),(1,-f,0),(f,0,1),(f,0,-1)])/np.sqrt(1+f*f)
maxima={}
for d,lines in ((2,lines2),(3,lines3)):
    n=d*(d+1)//2;V=np.array([whiten(x) for x in lines])
    err=np.max(abs(V@V.T-n*np.eye(n)));assert err<1e-12
    maxima[str(d)]=dict(whitened_Gram_residual=float(err),joint_density=float(n**n/math.factorial(n)))
out=dict(counts=[multiplicity_check(d) for d in [2,3,7,23]],direct_quantum_spectra=[actual_spectrum(3,m) for m in range(5)],maxima=maxima,samples=[empirical(d) for d in [2,3]])
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
