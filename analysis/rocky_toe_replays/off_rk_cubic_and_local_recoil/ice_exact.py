#!/usr/bin/env python3
import sys, subprocess
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
p=subprocess.run([sys.argv[1]],check=True,capture_output=True,text=True)
r=[list(map(int,line.split())) for line in p.stdout.splitlines()]
n=len(r)
X=np.array([v[0] for v in r])/np.sqrt(8)
rows=[i for i,vs in enumerate(r) for _ in vs[1:]]
cols=[j for vs in r for j in vs[1:]]
A=csr_matrix((np.ones(len(rows)),(rows,cols)), shape=(n,n))
assert (A != A.T).nnz==0
D=np.asarray(A.sum(axis=1)).ravel()
k,labs=connected_components(A)
counts=np.bincount(labs)
print("states, components, giant, completely frozen",n,k,max(counts),sum(D==0))
probe_exact=np.zeros(3)
for m in np.arange(k):
    take=np.flatnonzero(labs==m)
    H=np.diag(D[take])-A[take,:][:,take].toarray()
    E,U=eigh(H)
    w=np.square(U.T @ X[take])/n
    probe_exact += np.array([np.dot(w,np.exp(-E*t)) for t in (0,.25/4,1./4)])
print("full RK uniform exact C at t*s²=(0,.25,1)",list(map(float,probe_exact)))
for v in (1,.99,.9,.7,0):
    vals=[]
    for m in np.flatnonzero(counts==max(counts)):
        take=np.flatnonzero(labs==m)
        H=np.diag(v*D[take])-A[take,:][:,take].toarray()
        E,U=eigh(H)
        f=X[take]*U[:,0]
        weights=np.square(U.T@f)
        energies=E-E[0]
        if v==1:
            g,h=A[take,:][:,take].nonzero()
            assert abs(sum(weights*energies)-np.square(X[take[g]]-X[take[h]]).sum()/(2*len(take)))<1e-9
        ix=np.flatnonzero((weights>1e-9)&(energies>1e-9))[0]
        vals.append(tuple(float(x) for x in (E[0],energies[ix],weights[abs(energies-energies[ix])<1e-8].sum(),sum(weights),np.dot(weights,np.exp(-energies/4)))))
    print("v =",v,"E0, first nonzero probe gap, weight, total, C(t=1/4)",vals)

