"""Four-dimensional U(1) overlap index on a product of magnetic two-tori."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json,itertools
from pathlib import Path
R=Path(__file__).resolve().parent.parent
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1.,-1.]);I2=np.eye(2)
gam=[np.kron(sx,sx),np.kron(sx,sy),np.kron(sx,sz),np.kron(sy,I2)]
g5=gam[0]@gam[1]@gam[2]@gam[3]
assert np.max(abs(g5@g5-np.eye(4)))<1e-12
def run(L,q1,q2,m,check=False):
    N=L**4;sites=list(itertools.product(range(L),repeat=4));idx={s:i for i,s in enumerate(sites)}
    H=(4-m)*np.kron(np.eye(N),g5).astype(complex)
    for mu,g in enumerate(gam):
        q=q1 if mu<2 else q2;p=mu//2*2
        plus=g5@(g-np.eye(4))/2;minus=g5@(-g-np.eye(4))/2
        for i,s in enumerate(sites):
            t=list(s);t[mu]=(t[mu]+1)%L;j=idx[tuple(t)]
            u=np.exp(-2j*np.pi*q*s[p+1]/L**2) if mu%2==0 else (np.exp(2j*np.pi*q*s[p]/L) if s[mu]==L-1 else 1)
            H[4*i:4*i+4,4*j:4*j+4]+=u*plus
            H[4*j:4*j+4,4*i:4*i+4]+=u.conjugate()*minus
    assert np.max(abs(H-H.conj().T))<1e-12
    if check:e,Q=np.linalg.eigh(H)
    else:e=np.linalg.eigvalsh(H)
    gap=float(min(abs(e)));assert gap>1e-8
    index=int(round(-sum(np.sign(e))/2));out=dict(L=L,q1=q1,q2=q2,m=m,index=index,gap=gap,dim=len(e))
    if check:
        C=np.kron(np.eye(N),g5);S=(Q*np.sign(e))@Q.conj().T;D=np.eye(4*N)+C@S
        out['GW']=float(np.max(abs(C@D+D@C-D@C@D)))
        out['zero_modes']=int(sum(np.linalg.svd(D,compute_uv=False)<1e-9));assert out['zero_modes']>=abs(index)
    return out
rows=[]
for q1,q2,m,check in [(1,1,1,True),(-1,1,1,False),(1,0,1,False),(2,2,1,False),(1,1,3,False),(1,1,5,False),(1,1,7,False),(1,1,9,False)]:
    r=run(4,q1,q2,m,check);rows.append(r);print(json.dumps(r),flush=True)
(R/'data'/'toe_20261201_overlap_4d_index.json').write_text(json.dumps(rows,indent=2)+'\n')
