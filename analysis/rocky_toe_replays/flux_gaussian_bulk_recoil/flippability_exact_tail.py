#!/usr/bin/env python3
"""Exact finite right-tail test at conventional L2, with a ground-state left boundary."""
import subprocess,sys
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import expm_multiply,eigsh
lines=subprocess.run([sys.argv[1]],capture_output=True,text=True,check=True).stdout.splitlines()
docs=[np.fromstring(s,sep=' ',dtype=np.int32) for s in lines];del lines
xyz=np.array([x[:3] for x in docs]); columns=np.concatenate([x[3:] for x in docs]);rows=np.repeat(np.arange(len(docs)),[len(x)-3 for x in docs]);del docs
n=len(xyz); A=csr_matrix((np.ones(len(rows)),(rows,columns)),shape=(n,n))
E=xyz[:,2];D=np.asarray(A.sum(axis=1)).ravel(); y=xyz[:,0]/np.sqrt(8)
H=.02*diags(E)-A
vals,vec=eigsh(H,k=1,which='SA',tol=1e-12)
g=vec[:,0];g*=np.sign(g.sum());H=H-vals[0]*diags(np.ones(n))
G=np.exp(-.0598864*E+.090185*D);G/=g@G
for tail in [.3,.6,1.2,2.4]:
  vals=[]
  for j in (2,3,4):
    f=expm_multiply(-(0.6+tail-.15*j)*H,G)
    f=(f*y)@expm_multiply(-(.15*j)*H,y*g)
    vals.append(f)
  print("tail, C2:C4, F",tail,vals,(vals[0]-2*vals[1]+vals[2])/2)

