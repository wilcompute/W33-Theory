#!/usr/bin/env python3
"""Resolve W=0,1,2 energies in the active 2^3 volumes at conventional couplings."""
import subprocess, sys
import numpy as np
from scipy.sparse import csr_matrix, diags
from scipy.sparse.linalg import eigsh
mus=(.02,.5,2.,10.,40.)
allE=[]
for W in (0,1,2):
    rr=[np.fromstring(l,sep=" ",dtype=np.int32) for l in subprocess.check_output([sys.argv[1],str(W)],text=True).splitlines()]
    n=len(rr)
    E=diags(np.array([r[2] for r in rr],dtype=float))
    rows=np.repeat(np.arange(n),[len(r)-3 for r in rr]);cols=np.concatenate([r[3:] for r in rr]);del rr
    A=csr_matrix((np.ones(len(cols)),(rows,cols)),shape=(n,n))
    assert (A!=A.T).nnz==0 and np.min(E.diagonal())==2*W
    vals=[]
    for mu in mus:
        H=mu*E-A
        v,u=eigsh(H,k=1,which="SA",v0=np.ones(n)/np.sqrt(n),tol=1e-12)
        res=np.linalg.norm(H@u[:,0]-v[0]*u[:,0])
        assert res<5e-9
        vals.append((v[0],res))
    allE.append(vals)
    print(W,n,vals,flush=True)
for i,mu in enumerate(mus):
    d1=allE[1][i][0]-allE[0][i][0];d2=allE[2][i][0]-allE[0][i][0]
    print(f"mu {mu:.3g} W1 cost {d1:.10f} W2 cost {d2:.10f} W2/W1 {d2/d1:.8f}",flush=True)
    assert d1>0 and d2>0
