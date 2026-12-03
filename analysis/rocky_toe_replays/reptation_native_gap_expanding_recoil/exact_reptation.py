#!/usr/bin/env python3
"""Sparse symmetric-boundary L2 path target; separate calibration from sampler."""
import subprocess,sys
import numpy as np
from scipy.sparse import csr_matrix,diags
from scipy.sparse.linalg import expm_multiply,eigsh
from numpy.polynomial.legendre import leggauss
lines=subprocess.run([sys.argv[1]],capture_output=True,text=True,check=True).stdout.splitlines()
docs=[np.fromstring(s,sep=' ',dtype=np.int32) for s in lines];del lines
xyz=np.array([x[:3] for x in docs]); columns=np.concatenate([x[3:] for x in docs]);rows=np.repeat(np.arange(len(docs)),[len(x)-3 for x in docs]);del docs
n=len(xyz); A=csr_matrix((np.ones(len(rows)),(rows,columns)),shape=(n,n))
E=xyz[:,2];D=np.asarray(A.sum(axis=1)).ravel(); y=xyz[:,0]/np.sqrt(8); q=2.; s=.3
AY=A.multiply(csr_matrix((((y[rows]-y[columns])/q)**2,(rows,columns)),shape=(n,n)))
H=.02*diags(E)-A;vals,vec=eigsh(H,k=1,which='SA',tol=1e-12); g=vec[:,0]; H=H-vals[0]*diags(np.ones(n))
G=np.exp(-.0598864*E+.090185*D);G/=np.linalg.norm(G)
for h in (8,10):
  T=(4+2*h)*s/q
  p0=expm_multiply(-(T/2)*H,G);Z=p0@p0
  def C(j):
      p1=expm_multiply(-(T-j*s/q)/2*H,G)*y
      p2=expm_multiply(-(j*s/q)*H,p1)
      return p1@p2/Z
  cs=np.array([C(j) for j in (0,2,3,4)])
  g_nodes,g_weights=leggauss(6)
  M=0.
  for node,w in zip(g_nodes,g_weights):
      t=T/2+node*s/q
      M+=.25*w*(expm_multiply(-t*H,G)@(AY@expm_multiply(-(T-t)*H,G)))/Z
  print("tail",h*s/q,"T",T,"C0,C2,C3,C4",cs,"M",M,"F",(cs[1]-2*cs[2]+cs[3])/q,flush=True)

