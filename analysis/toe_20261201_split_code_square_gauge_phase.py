"""Full 2x2 square Z3 gauge-Higgs test using actual split-code leading coefficients."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json,itertools
from scipy.sparse.linalg import LinearOperator,eigsh
from pathlib import Path
R=Path(__file__).resolve().parent.parent
V=list(itertools.product(range(2),repeat=2));E=[(v,mu) for v in V for mu in range(2)];n=len(E);N=3**n;pw=3**np.arange(n)
def shift(v,mu):a=list(v);a[mu]=(a[mu]+1)%2;return tuple(a)
ix={e:i for i,e in enumerate(E)};D=(np.arange(N)[:,None]//pw)%3
C=np.zeros((4,n),int);stars=[]
for i,v in enumerate(V):
    for e,s in [((v,0),1),((shift(v,0),1),1),((shift(v,1),0),-1),((v,1),-1)]:C[i,ix[e]]+=s
    a=np.zeros(n,int)
    for mu in range(2):a[ix[v,mu]]+=1;a[ix[shift(v,mu),mu]]-=1
    stars.append(a)
assert np.max(abs(C@np.array(stars).T))==0
def perms(A):return np.array([((D+s*a)%3@pw).astype(np.int32) for a in A for s in [1,2]])
P=perms(np.eye(n,dtype=int));S=perms(stars);link=np.cos(2*np.pi*D/3).sum(1);flux=np.cos(2*np.pi*(D@C.T%3)/3).sum(1)
rows=[]
for name,K,g in [('control',3.375,0),('19_site_min_ratio',3.375,4),('28_site',3,32/3)]:
    for hrel in [.05,.15]:
        h=hrel*K;diag=-2*K*flux-2*link
        def apply(x):return diag*x-h*x[P].sum(0)-g*x[S].sum(0)
        op=LinearOperator((N,N),matvec=apply,dtype=float)
        ev,U=eigsh(op,k=12,which='SA',tol=1e-10,ncv=60);ev=np.sort(ev);res=max(np.linalg.norm(apply(U[:,i])-ev[i]*U[:,i]) for i in range(len(ev)))
        row=dict(name=name,K=K,g_over_J=g,h_over_K=hrel,dim=N,relative_energies=(ev-ev[0]).tolist(),band_spread=float(ev[8]-ev[0]),gap_above_nine=float(ev[9]-ev[8]),residual=float(res))
        rows.append(row);print(json.dumps(row),flush=True)
(R/'data'/'toe_20261201_split_code_square_gauge_phase.json').write_text(json.dumps(rows,indent=2)+'\n')
