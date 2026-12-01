"""Overlap regulator index and gauge covariance, two-dimensional flux diagnostic."""
import os
os.environ['OPENBLAS_NUM_THREADS']='2'
os.environ['OMP_NUM_THREADS']='2'
import numpy as np,json
from pathlib import Path
R=Path(__file__).resolve().parent.parent
sx=np.array([[0,1],[1,0]],complex);sy=np.array([[0,-1j],[1j,0]],complex);sz=np.diag([1.,-1.])
def shifts(L,q):
    N=L*L;U=np.zeros((N,N),complex);V=U.copy()
    for x in range(L):
        for y in range(L):
            i=x+L*y
            U[i,(x+1)%L+L*y]=np.exp(-2j*np.pi*q*y/N)
            V[i,x+L*((y+1)%L)]=np.exp(2j*np.pi*q*x/L) if y==L-1 else 1
    return U,V
def run(L,q,m):
    U,V=shifts(L,q);N=L*L;I=np.eye(2*N)
    W=(2-m)*I
    W=W.astype(complex)
    for T,g in [(U,sx),(V,sy)]:
        W+=np.kron((T-T.conj().T)/2,g)-np.kron((T+T.conj().T)/2,np.eye(2))
    G=np.kron(np.eye(N),sz);H=G@W
    assert np.max(abs(H-H.conj().T))<1e-12
    e,Q=np.linalg.eigh(H);assert min(abs(e))>1e-8
    sign=(Q*np.sign(e))@Q.conj().T
    D=I+G@sign;idx=int(round(-sum(np.sign(e))/2))
    gw=np.max(abs(G@D+D@G-D@G@D))
    rng=np.random.default_rng(42);phase=np.repeat(np.exp(1j*rng.normal(size=N)),2)
    Hg=phase[:,None]*H*phase.conj()[None,:]
    eg,Qg=np.linalg.eigh(Hg);Dg=I+G@((Qg*np.sign(eg))@Qg.conj().T)
    cov=np.max(abs(Dg-phase[:,None]*D*phase.conj()[None,:]))
    assert gw<1e-10 and cov<1e-10
    return dict(L=L,q=q,m=m,index=idx,gap=float(min(abs(e))),GW=float(gw),covariance=float(cov))
rows=[]
for q in [-6,-4,-3,-2,-1,0,1,2,3,4,6]:
    row=run(12,q,1);rows.append(row);print(json.dumps(row),flush=True)
for m in [-1,.5,1.5,2.5,3.5,4.5]:
    row=run(8,1,m);rows.append(row);print(json.dumps(row),flush=True)
(R/'data'/'toe_20261201_overlap_flux_index.json').write_text(json.dumps(rows,indent=2)+'\n')
