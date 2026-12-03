#!/usr/bin/env python3
"""Moment-bounded Euclidean band test. --ed takes previous spin1_exact executable."""
import argparse
import subprocess
import numpy as np
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import expm_multiply, eigsh
from scipy.optimize import brentq

# For r(y)=(e^-y-e^-2y)^2/y, the log-derivative times y
# is 2y/expm1(y)-2y-1, strictly decreasing from 1 to -infinity.
r_peak=brentq(lambda y:2*y/np.expm1(y)-2*y-1, .01, 2)
def beta(s,x):
    return np.exp(-2*s*x)*np.expm1(-s*x)**2/x
def success(F,M,s,a,b):
    assert 0<a<b and s>0
    peak=r_peak/s
    leak=max(beta(s,min(a,peak)),beta(s,max(b,peak)))
    inside=beta(s,min(b,max(a,peak)))
    return np.linalg.eigvalsh((F-leak*M)/(inside-leak if inside>leak else inside)), leak, inside
def controls():
    for q in [0.1,.05,.025,.0125,.00625]:
        vals=[]
        for x in [1.5,q,1/q]:
            # All have m1/q^2 equal to I; their weights are q/x.
            vals.append(beta(.3,x))
        print("q %.5f | finite-speed %.9f z=2 %.9f gapped %.9g"% (q,*vals))
def ed(exe):
    lines=subprocess.run([exe],capture_output=True,text=True,check=True).stdout.splitlines()
    rr=[np.fromstring(line,dtype=np.int32,sep=' ') for line in lines]
    a=np.array([r[:3] for r in rr]); cols=np.concatenate([r[3:] for r in rr])
    rows=np.repeat(np.arange(len(rr)),[len(r)-3 for r in rr]); del rr
    A=csr_matrix((np.ones(len(cols)),(rows,cols)),shape=(len(a),len(a)))
    assert (A!=A.T).nnz==0
    D=diags(np.asarray(A.sum(axis=1)).ravel())
    q=2.; s=.3
    for delta in [0.,1.]:
        H=(1-delta)*D-A+.02*diags(a[:,2].astype(float)); n=len(a)
        vals,vecs=eigsh(H,k=1,which='SA',tol=2e-12,v0=np.ones(n)/np.sqrt(n))
        E=vals[0]; g=vecs[:,0]
        H=H-E*diags(np.ones(n))
        p=a[:,:2]/np.sqrt(8)*g[:,None]
        p-=g[:,None]*(g@p)
        M=p.T@(H@p)/q**2
        # ||exp(-sH/q)p-exp(-2sH/q)p||^2 is stable and PSD.
        r=expm_multiply((-s/q)*H,p)
        r-=expm_multiply((-s/q)*H,r)
        F=r.T@r/q
        for lo,hi in [(.3,4),(.6,3.25),(.9,2.2),(1.2,2.0)]:
            ev,leak,inside=success(F,M,s,lo,hi)
            print(f"delta {delta} E {E:.10f} m1/q2 {M[0,0]:.8f} filter {F[0,0]:.8f} band [{lo},{hi}] lower eigs {ev} leakage coeff {leak:.7f}")
        assert np.linalg.eigvalsh(F).min()>0
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--ed'); a=p.parse_args()
    controls()
    if a.ed: ed(a.ed)
