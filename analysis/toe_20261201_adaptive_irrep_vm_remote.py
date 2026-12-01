"""SU(3) Schur-Weyl exchange in arbitrary three-row shapes; compare syndrome sectors."""
import os,json,math,time
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from pathlib import Path
def run(shape):
    n=sum(shape);ts=[];counts=[0,0,0]
    def rec(t):
        if len(t)==n:ts.append(tuple(t));return
        for r in range(3):
            if counts[r]<shape[r] and (r==0 or counts[r]<counts[r-1]):
                counts[r]+=1;t.append(r);rec(t);t.pop();counts[r]-=1
    rec([]);D=len(ts);idx={t:i for i,t in enumerate(ts)}
    hooks=math.prod(shape[r]-c+sum(shape[j]>c for j in range(r+1,3)) for r in range(3) for c in range(shape[r]))
    assert D==math.factorial(n)//hooks
    p,q=shape[0]-shape[1],shape[1]-shape[2];irrep=(p+1)*(q+1)*(p+q+2)//2
    rr=[];cc=[];vv=[];J=[1+.2*math.cos(k*1.731) for k in range(n-1)]
    t0=time.perf_counter()
    for i,t in enumerate(ts):
        a=[0,0,0];v=[]
        for r in t:v.append(a[r]-r);a[r]+=1
        diag=0
        for k,j in enumerate(J):
            d=v[k+1]-v[k];diag+=j/d
            if abs(d)>1:
                u=list(t);u[k],u[k+1]=u[k+1],u[k]
                rr.append(i);cc.append(idx[tuple(u)]);vv.append(j*math.sqrt(1-1/d**2))
        rr.append(i);cc.append(i);vv.append(diag)
    H=coo_matrix((vv,(rr,cc)),shape=(D,D)).tocsr()
    E,V=eigsh(H,k=2,which='SA',v0=np.random.default_rng(42).normal(size=D),tol=1e-10)
    o=np.argsort(E);E=E[o];V=V[:,o];res=float(np.max(np.linalg.norm(H@V-V*E,axis=0)))
    assert res<1e-7
    return dict(shape=shape,n=n,irrep=irrep,multiplicity=D,physical_sector=D*irrep,full=3**n,nnz=H.nnz,sparse_bytes=H.data.nbytes+H.indices.nbytes+H.indptr.nbytes,energy=E.tolist(),residual=res,seconds=time.perf_counter()-t0)
if __name__=='__main__':
    rows=[]
    for shape in [(3,3,3),(4,3,2),(4,4,4),(5,4,3),(5,4,4),(5,5,5),(6,5,4),(6,6,6),(7,6,5)]:
        r=run(shape);rows.append(r);print(json.dumps(r),flush=True)
    (Path(__file__).resolve().parent.parent/'data'/'toe_20261201_adaptive_irrep_vm_remote.json').write_text(json.dumps(rows,indent=2)+'\n')
