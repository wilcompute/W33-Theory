"""Exact finite-cube Doob control for split-path variance and inner allocation."""
import sys,subprocess
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh,expm_multiply

rr=[np.fromstring(l,dtype=np.int32,sep=' ') for l in subprocess.check_output([sys.argv[1]],text=True).splitlines()]
a=np.array([r[:3] for r in rr]);cols=np.concatenate([r[3:] for r in rr]);rows=np.repeat(np.arange(len(rr)),[len(r)-3 for r in rr]);del rr
A=csr_matrix((np.ones(len(cols)),(rows,cols)),shape=(len(a),len(a)))
assert (A!=A.T).nnz==0
H=-A+.02*diags(a[:,2].astype(float))
evals,vecs=eigsh(H,k=1,which='SA',v0=np.ones(len(a)),tol=1e-12)
g=np.abs(vecs[:,0]);p0=g*g;H=H-evals[0]*diags(np.ones(len(a)))
f=a[:,0]/np.sqrt(8); f=f-p0@f
q,s,h=2.,.3,.5
def Q(t,value):
    return expm_multiply(-t*H,g*value)/g
for j in (0,1,2):
    t1=(s+j*h/2)/q;t2=(2*s+j*h/2)/q
    y=Q(t1,f)-Q(t2,f)
    v=Q(t1,f*f)+Q(t2,f*f)-2*Q(t1,f*Q(t2-t1,f))-y*y
    assert np.min(v)>-1e-10
    G=p0@(y*y)/q
    a0=(p0@(y**4)-(p0@(y*y))**2)/q**2
    a1=2*(p0@(v*y*y))/q**2
    a2=(p0@(v*v))/q**2
    V=lambda m:a0+a1/m+a2/m**2
    print(f"j {j} G {G:.12g} variance parts {(a0,a1,a2)} ideal SD gains {[np.sqrt(V(1)/V(m)) for m in (2,4,8,16)]}",flush=True)
    for c0 in (0,4,16,64):
        m=min(range(1,201),key=lambda m:(c0+2*m)*V(m))
        gain=np.sqrt((c0+2)*V(1)/((c0+2*m)*V(m)))
        print(f"  outer cost/half cost {c0}, optimal halves {m} per side, matched-cost SD gain {gain:.5f}",flush=True)

# Compare two unbiased implementations of the SAME concentration quadratic
# D=G2−2 z* G1+z*² G0, using common paths for the separate-moment method.
from functools import lru_cache
@lru_cache(None)
def mean(t): return Q(t,f)
@lru_cache(None)
def pair(t,u):
    i,j=sorted((t,u))
    return Q(i, f*mean(round(j-i,10)))
def eval_family(times, weights):
    mu=np.stack([sum(w*mean(t) for w,t in zip(ws,ts)) for ws,ts in zip(weights,times)])
    n=len(times); cov=np.empty((n,n,len(g)))
    for k in range(n):
        for l in range(n):
            cov[k,l]=sum(w*y*pair(t,u) for t,w in zip(times[k],weights[k])
                                      for u,y in zip(times[l],weights[l]))-mu[k]*mu[l]
    return mu,cov
def parts(mu,cov,co):
    v=co[:,None]*mu
    y=(co[:,None]*mu**2).sum(axis=0)
    a0=(p0@(y*y)-(p0@y)**2)/q**2
    a1=2*p0@np.einsum('ix,ijx,jx->x',v,cov,v)/q**2
    a2=p0@np.einsum('i,ijx,j->x',co,cov**2,co)/q**2
    return p0@y/q,np.array([a0,a1,a2])
z0=.47
ts=[[(s+j*h/2)/q,(2*s+j*h/2)/q] for j in (0,1,2)]
m,c=eval_family(ts,[[1,-1]]*3)
p1=parts(m,c,np.array([z0*z0,-2*z0,1.]))
m,c=eval_family([[s/q,2*s/q,(s+h)/q,(2*s+h)/q]],[[-z0,z0,1,-1]])
p2=parts(m,c,np.array([1.]))
np.testing.assert_allclose(p1[0],p2[0],rtol=1e-8)
print("direct concentration mean",p2[0],"same-path moment parts",p1[1],"direct-difference parts",p2[1])
for n in (1,4,8,16,64):
    ratio=np.sqrt((p1[1]@np.array([1,1/n,1/n**2]))/(p2[1]@np.array([1,1/n,1/n**2])))
    print("paired-concentration SD gain direct vs separate moments, m",n,ratio)
