#!/usr/bin/env python3
"""Positive three-moment test for a common finite-speed pole or narrowing band."""
import argparse, subprocess
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import eigsh, expm_multiply

def diagnostics(G, step, width=(.2,.4,.8)):
    g0,g1,g2=G
    z=float(np.trace(g1)/np.trace(g0))
    x=-np.log(z)/step
    M=g2-2*z*g1+z*z*g0
    psd_min=np.linalg.eigvalsh(M)[0]
    assert psd_min>-1e-12
    v=eigh(M,g0,eigvals_only=True)
    block=np.block([[g0,g1],[g1,g2]])
    assert np.linalg.eigvalsh(block)[0]>-1e-12
    print("filtered eigenvalues",np.linalg.eigvalsh(g0),"center omega/q",x,"worst z variance",v[-1])
    for eps in width:
        decay=z*(-np.expm1(-step*eps))
        print('  half width',eps,'common-band fraction lower',max(0.,1-v[-1]/decay**2))
    return float(v[-1])

def synthetic(h):
    # These are positive FILTERED measures. Finite-speed lines can be
    # realized before filtering by dividing their weights by K_s(x)>0.
    z=.4; d=.12
    scenarios=[
      ("common pole",[(z,np.eye(2))]),
      ("two speeds identical first moment",[(z-d,np.eye(2)/2),(z+d,np.eye(2)/2)]),
      ("distinct polarization speeds",[(z-d,np.diag([1,0])),(z+d,np.diag([0,1]))]),
    ]
    for name,masses in scenarios:
        G=[sum(z**j*m for z,m in masses) for j in range(3)]
        print(name)
        v=diagnostics(G,h)
        assert abs(v-(0 if name=="common pole" else d*d))<1e-14
    # In polarized case block Schur vanishes, but single-speed witness does not.
    assert np.allclose(G[2],G[1]@np.linalg.solve(G[0],G[1]))

def ed(exe,s,h):
    lines=subprocess.run([exe],capture_output=True,text=True,check=True).stdout.splitlines()
    rr=[np.fromstring(l,dtype=np.int32,sep=' ') for l in lines]
    a=np.array([r[:3] for r in rr]); cols=np.concatenate([r[3:] for r in rr])
    rows=np.repeat(np.arange(len(rr)),[len(r)-3 for r in rr]); del rr
    A=csr_matrix((np.ones(len(cols)),(rows,cols)),shape=(len(a),len(a)))
    assert (A!=A.T).nnz==0
    D=diags(np.asarray(A.sum(axis=1)).ravel())
    q=2.
    for delta in [0.,1.]:
        H=(1-delta)*D-A+.02*diags(a[:,2].astype(float)); n=len(a)
        vals,vecs=eigsh(H,k=1,which='SA',tol=2e-12,v0=np.ones(n)/np.sqrt(n))
        E=vals[0]; g=vecs[:,0]
        H=H-E*diags(np.ones(n))
        p=a[:,:2]/np.sqrt(8)*g[:,None]
        p-=g[:,None]*(g@p)
        first=expm_multiply((-s/q)*H,p)
        r=first-expm_multiply((-s/q)*H,first)
        t=expm_multiply((-h/q)*H,r)
        G=[r.T@r/q,(r.T@t+t.T@r)/(2*q),t.T@t/q]
        print('ED L=2 mu=.02 delta',delta,'s',s,'h',h)
        diagnostics(G,h)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--ed');p.add_argument('--s',type=float,default=.3);p.add_argument('--h',type=float,default=.5)
    a=p.parse_args();synthetic(a.h)
    if a.ed: ed(a.ed,a.s,a.h)
