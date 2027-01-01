"""Intersect two walls. Periodic transverse plane, one even-even sector."""
import os
for k in ['OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS']:os.environ[k]='1'
import numpy as np,json
from pathlib import Path
from scipy.sparse import csr_matrix,eye
from scipy.sparse.linalg import eigsh
p=Path(__file__).resolve().parent
X=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
A=np.array([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
E=A*(1+X.T[:,:,None]*X.T[:,None,:])/2
B=(E[1]+E[2])/np.sqrt(2)
T=(E[1]-E[2])/np.sqrt(2)
def run(L,d):
    n=L*L*4
    x,y,j=np.indices((L,L,4)).reshape(3,n)
    def step(o):
        r=((x+(X[j,0]+o)//2)%L*L+(y+(X[j,1]+o)//2)%L)*4+j
        if o==1:C=np.broadcast_to(E.sum(0)/np.sqrt(3),(n,4,4))
        else:
            s=np.where(x<L//2,7/25,24/25)
            c=np.sqrt(1-s*s)
            phase=np.where(y<L//2,-d,d)
            C=(s[:,None,None]*B+c[:,None,None]*E[0])*np.cos(d)+np.sin(phase[:,None,None])*T
        return csr_matrix((C[np.arange(n),j].ravel(),(np.repeat(r,4),(4*(np.arange(n)//4)[:,None]+np.arange(4)).ravel())),shape=(n,n))
    U=step(-1)
    W=-step(1)@U
    assert abs(W.T@W-eye(n)).max()<1.e-12
    v,Z=eigsh(2*eye(n)-W-W.T,k=8,which='SA',tol=1e-10,v0=np.random.default_rng(3).normal(size=n),ncv=40)
    Z=Z[:,:4]
    D=X[j,2,None]
    P=U@Z
    Q=W@Z
    V=(Q.T@(D*Q)+P.T@(D*P))/2
    assert np.linalg.norm(V,2)<=1/np.sqrt(3)+1e-12
    # Localize the four-dimensional low subspace before estimating slopes.
    a,b=[np.cos(2*np.pi*q/L)[:,None] for q in (x,y)]
    _,M=np.linalg.eigh(Z.T@((a+2*b)*Z))
    Y=Z@M
    out=dict(L=L,delta=d,singular=np.sqrt(np.maximum(0,v)).tolist(),velocity=np.linalg.eigvalsh(V).tolist(),
        centers=[np.diag(Y.T@(q*Y)).tolist() for q in (a,b)],local=np.diag(M.T@V@M).tolist())
    print(L,d,v[0],v[4],out["local"],flush=True)
    return out
rows=[run(n,.24) for n in [16,24,32,48]]
rows.append(run(48,-.24))
assert np.max(abs(np.array(rows[-1]['local'])+rows[-2]['local']))<1e-5
assert rows[-1]['singular'][3]<.0002 and rows[-1]['singular'][4]>.2
assert np.allclose(abs(np.array(rows[-1]['local'])),1/np.sqrt(3),atol=1e-5)
(p/'line.json').write_text(json.dumps(rows,indent=1)+'\n')
