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
q=2.;s=.3;h=.7;T=(4*s+2*h+5.3)/q
g=np.exp(-.18*x[:,2]);g/=np.linalg.norm(g); y=x[:,0]/np.sqrt(8)
p=expm_multiply(-T/2*H,g);Z=p@p
def C(t,offset=0):
  p1=expm_multiply(-((T-t)/2-offset)*H,g)*y
  p2=expm_multiply(-((T-t)/2+offset)*H,g)*y if offset else p1
  return p2@expm_multiply(-t*H,p1)/Z
vec=[]
for j in range(3):
    t=(s+j*h/2)/q
    u=(2*s+j*h/2)/q
    def w(b):
        return expm_multiply(-b*H,y*expm_multiply(-(T/2-b)*H,g))
    a=w(t);b=w(u);v=a-b
    vec.append(v)
    val=(v@v)/(Z*q)
    qf=(C(2*t)-2*C(t+u)+C(2*u))/q
    print(f'j {j} conditional {val:.14g} raw-symmetric {qf:.14g} difference {val-qf:.6g}',flush=True)
d=vec[2]-.5*sum(np.exp(-h*np.array([1.15,1.65])))*vec[0]
print("direct D at centered speed target",d@d/(Z*q),"D/G0",(d@d)/(vec[0]@vec[0]))
