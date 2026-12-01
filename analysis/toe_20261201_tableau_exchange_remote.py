"""Exact Schur-Weyl singlet multiplicity dynamics, sparse Young orthogonal form."""
import json, math, os, time
os.environ.setdefault("OMP_NUM_THREADS","2")
os.environ.setdefault("OPENBLAS_NUM_THREADS","2")
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def tableaux(m):
    paths=[]
    def rec(rows,counts):
        if len(rows)==3*m:
            paths.append(tuple(rows)); return
        for j in range(3):
            if counts[j]<m and (j==0 or counts[j]<counts[j-1]):
                counts[j]+=1; rows.append(j); rec(rows,counts); rows.pop(); counts[j]-=1
    rec([],[0,0,0]); return paths
def run(m):
    ts=tableaux(m); n=3*m; D=len(ts); idx={t:i for i,t in enumerate(ts)}
    weights=[1+.2*math.cos(i*1.731) for i in range(n-1)]
    rr=[];cc=[];vv=[]
    for i,t in enumerate(ts):
        count=[0,0,0]; content=[]
        for r in t:
            content.append(count[r]-r);count[r]+=1
        diag=0.
        for k,J in enumerate(weights):
            d=content[k+1]-content[k]; diag+=J/d
            if abs(d)>1:
                u=list(t);u[k],u[k+1]=u[k+1],u[k]
                rr.append(i);cc.append(idx[tuple(u)]);vv.append(J*math.sqrt(1-1/d**2))
        rr.append(i);cc.append(i);vv.append(diag)
    H=coo_matrix((vv,(rr,cc)),shape=(D,D)).tocsr()
    sym=H-H.T
    assert not sym.nnz or max(abs(sym.data))<1e-12
    v0=np.random.default_rng(42).normal(size=D)
    E,U=eigsh(H,k=2,which='SA',v0=v0,tol=1e-10)
    order=np.argsort(E);E=E[order];U=U[:,order]
    residual=float(np.max(np.linalg.norm(H@U-U*E,axis=0)))
    assert residual<1e-7
    hook=math.factorial(n)//math.prod(m-c+2-r for r in range(3) for c in range(m))
    assert D==hook
    return dict(n=n,physical=3**n,singlet=D,nnz=H.nnz,compression=3**n/D,energies=E.tolist(),gap=float(E[1]-E[0]),residual=residual)
if __name__=='__main__':
    results=[]
    for m in [2,3,4,5,6]:
        row=run(m);results.append(row);print(json.dumps(row),flush=True)
    from pathlib import Path
    out=Path(__file__).resolve().parent.parent/'data'/'toe_20261201_tableau_exchange_remote.json'
    out.write_text(json.dumps(results,indent=2)+'\n')
