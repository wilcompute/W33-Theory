#!/usr/bin/env python3
"""Finite-path L2 calibration for all three conditional moments."""
import subprocess,sys
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import expm_multiply,eigsh
rr=[np.fromstring(z,sep=' ',dtype=np.int32) for z in subprocess.run([sys.argv[1]],capture_output=True,text=True,check=True).stdout.splitlines()]
x=np.array([r[:3] for r in rr]); cols=np.concatenate([r[3:] for r in rr]); rows=np.repeat(np.arange(len(rr)),[len(r)-3 for r in rr]);del rr
n=len(x);A=csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(n,n))
H=-A+.02*diags(x[:,2]); eg=eigsh(H,which='SA',k=1,return_eigenvectors=False)[0];H-=eg*diags(np.ones(n))
q=2.;s=.3;h=.5;T=(4*s+2*h+4.8)/q
g=np.exp(-.18*x[:,2]);g/=np.linalg.norm(g); y=x[:,0]/np.sqrt(8)
p=expm_multiply(-T/2*H,g);Z=p@p
def C(t,offset=0):
  p1=expm_multiply(-((T-t)/2-offset)*H,g)*y
  p2=expm_multiply(-((T-t)/2+offset)*H,g)*y if offset else p1
  return p2@expm_multiply(-t*H,p1)/Z
ans=[]
for j in range(3):
  seq=[C((k*s+j*h)/q) for k in (2,3,4)]
  F=(seq[0]-2*seq[1]+seq[2])/q;ans.append(F)
  print('j',j,'C',seq,'G',F,flush=True)
z=ans[1]/ans[0]; var=ans[2]/ans[0]-z*z
print('S',C(0),'T',T,'z',z,'speed',-np.log(z)/h,'var',var)

offset=.9/q
Gt=[]
for j in range(3):
    seq=[C((k*s+j*h)/q,offset) for k in (2,3,4)]
    Gt.append((seq[0]-2*seq[1]+seq[2])/q)
print("outermost center offset",offset,"moments",Gt,"differences",np.array(Gt)-ans)
