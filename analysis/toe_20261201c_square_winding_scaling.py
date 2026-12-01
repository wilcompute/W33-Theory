"""Exact fixed-flat-flux square-torus winding splittings with optimized gauge ratios."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from scipy.sparse.linalg import eigsh,LinearOperator
from pathlib import Path
root=Path(__file__).resolve().parents[1]
rows=[]
for L,M in [(2,2),(2,3),(3,3),(3,4)]:
    V=L*M;N=3**(V-1);pw=3**np.arange(V-1);v=np.arange(N,dtype=np.int64);s=np.c_[np.zeros(N,dtype=np.int8),(v[:,None]//pw%3).astype(np.int8)]
    P=[]
    for i in range(V):
        for a in [1,-1]:
            if i==0:P.append((((s[:,1:]-a)%3)@pw).astype(np.int32))
            else:P.append((v+(((s[:,i]+a)%3)-s[:,i])*pw[i-1]).astype(np.int32))
    P=np.array(P)
    edges=[]
    for x in range(L):
        for y in range(M):
            i=x*M+y;edges.extend([(i,((x+1)%L)*M+y,0,int(x==L-1)),(i,x*M+(y+1)%M,1,int(y==M-1))])
    twists=[(0,0),(1,0),(0,1),(1,1)] if L!=M else [(0,0),(1,0),(1,1)]
    for g in [4.,8.]:
        rr=[]
        for a,b in twists:
            tw=[a,b];diag=np.zeros(N)
            for i,j,k,c in edges:diag-=np.where((s[:,j]-s[:,i]+tw[k]*c)%3==0,2.,-1.)
            def apply(x):
                y=diag*x
                for p in P:y-=g*x[p]
                return y
            op=LinearOperator((N,N),matvec=apply,dtype=float)
            e,U=eigsh(op,k=2,which='SA',tol=1e-9,ncv=20,v0=np.ones(N)/np.sqrt(N));ix=np.argsort(e);e=e[ix];U=U[:,ix]
            rr.append(dict(twist=[a,b],ground=float(e[0]),gap=float(e[1]-e[0]),residual=float(max(np.linalg.norm(apply(U[:,j])-e[j]*U[:,j]) for j in range(2)))))
        row=dict(L=L,M=M,N=N,gOverJ=g,twists=rr,spread=max(x['ground'] for x in rr)-min(x['ground'] for x in rr),minGap=min(x['gap'] for x in rr))
        rows.append(row);print(json.dumps(row),flush=True)
out=dict(rows=rows,scope='Exact effective gauge-Higgs Hamiltonian at h_electric=0 in selected flat magnetic flux sector, gauge-fixed star orbit equals twisted ternary Potts on rectangular square torus. Nine winding sectors reduced by reflections/charge conjugation. No nonflat flux gap, nonzero electric field, thermodynamic phase proof or full microscopic simultaneous code Hamiltonian.')
(root/'data/toe_20261201c_square_winding_scaling.json').write_text(json.dumps(out,indent=2)+'\n')
