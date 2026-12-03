#!/usr/bin/env python3
from fractions import Fraction
"""Fixed-winding-sector control for the L=2 spin-1 Hamiltonian."""
import sys,subprocess,numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import eigsh
def run(W):
    p=subprocess.run([sys.argv[1],str(W)],capture_output=True,text=True,check=True)
    rr=[list(map(int,l.split())) for l in p.stdout.splitlines()]
    n=len(rr)
    f=np.array([r[2] for r in rr])
    rows=[i for i,r in enumerate(rr) for _ in r[3:]]
    cols=[j for r in rr for j in r[3:]]
    A=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(n,n))
    assert (A!=A.T).nnz==0
    D=diags(np.asarray(A.sum(axis=1)).ravel())
    norm=np.ones(n)/np.sqrt(n)
    vals=[]
    for mu in (.005,.02,.1,.5):
        H=D-A+mu*diags(f.astype(float))
        eg,u=eigsh(H,k=1,which='SA',tol=1e-10,v0=norm);u=u[:,0]
        vals.append((mu,float(eg[0]),float(np.linalg.norm(H@u-eg[0]*u))))
    return n,Fraction(int(f.sum()),n),vals
labels=[11,12,13] if len(sys.argv)>2 else [0,1,2]
if labels[0]!=0:labels=[0]+labels
r=[run(w) for w in labels]
for w,(n,f,vals) in enumerate(r):
    print(labels[w],n,'RK slope',f,'excess slope',f-r[0][1],flush=True)
    print('mu,eg,ritz residual, excess winding energy',[(m,e,s,e-r[0][2][i][1]) for i,(m,e,s) in enumerate(vals)],flush=True)
