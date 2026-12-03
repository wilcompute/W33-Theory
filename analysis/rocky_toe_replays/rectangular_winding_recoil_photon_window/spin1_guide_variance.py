#!/usr/bin/env python3
"""Exact L=2 guide quality test. Depends on spin1_exact.cpp and its prior header."""
import subprocess, sys
import numpy as np
from scipy import sparse, optimize
from scipy.sparse.linalg import eigsh
x=subprocess.Popen([sys.argv[1]],stdout=subprocess.PIPE,text=True)
rows=[]; cols=[]; ne=[]
for i,line in enumerate(x.stdout):
    a,b,e,*js=map(int,line.split()); ne.append(e); rows.extend([i]*len(js)); cols.extend(js)
assert x.wait()==0
N=len(ne); E=np.array(ne); A=sparse.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(N,N)); D=np.asarray(A.sum(axis=1)).ravel()
mu=.02; H=mu*sparse.diags(E)-A
evals,evs=eigsh(H,k=1,which='SA',tol=1e-11)
g=np.abs(evs[:,0]); assert np.all(g>0)
def report(a,b):
    u=np.exp(-a*E+b*D); u/=np.linalg.norm(u)
    el=(H@u)/u
    v=float(el@(u*u))
    var=float(((el-v)**2)@(u*u))
    return var**.5,v,(u@g)**2
def loss(ab): return report(*ab)[0]
for label,ans in [("uniform",(0,0)),("our guided runs",(.1,0)),("optimize E only",(optimize.minimize_scalar(lambda z:loss((z,0)),bounds=(-.2,.5),method="bounded").x,0)),("optimize E,D",optimize.minimize(loss,(.1,0),method="L-BFGS-B",bounds=((-0.2,.6),(-.15,.15))).x)]:
    print(label,tuple(map(float,ans)),"sigma(local E), variational E, squared overlap",tuple(map(float,report(*ans))),flush=True)
print("exact E",evals[0])

