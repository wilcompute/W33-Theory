"""Partner discovery. No adjacency or positions enter compete."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'record_polar_20261230'))
import numpy as np
from records import sphere,decode

def compete(R,i,N,seed):
    rng=np.random.default_rng(seed)
    G=1-2*R
    ev,U=np.linalg.eigh(G)
    Y=U[:,ev>1e-9]
    d=Y.shape[1]
    Y=Y*np.sqrt(ev[-d:])
    tally=np.zeros(len(R)); total=sq=0.
    # Isotropic correlated scores, retain the ith winner
    for k in range(0,N,10000):
        z=rng.normal(size=(min(10000,N-k),d))
        z/=np.linalg.norm(z,axis=1)[:,None]
        scores=z@Y.T
        a=scores[np.argmax(scores,1)==i]
        best=a[:,i]
        assert (best>0).all()
        weight=best**(-d)
        den=2*R[i].copy();den[i]=1
        gap=(best[:,None]-a)/den
        gap[:,i]=np.inf
        j=np.argmin(gap,1)
        tally+=np.bincount(j,weight,minlength=len(R))
        total+=weight.sum()
        sq+=weight@weight
    return tally/total,total**2/sq

def trial(n,N):
    X,_=sphere(n,1)
    R=(1-X@X.T)/2
    w,M,V=decode(R)
    K=2*M[0]*R[0]/(3*V[0])
    obs,ess=compete(R,0,N,991)
    p=obs/np.where(R[0]>1e-9,R[0],1)
    tv=lambda a,b:float(abs(a-b).sum()/2)
    return dict(n=n,N=N,ess=float(ess),tv=tv(K,obs),partner=tv(p/p.sum(),M[0]/M[0].sum()),false=float(obs[M[0]==0].sum()))

if __name__=='__main__':
    rows=[trial(n,N) for n in (24,60,100) for N in (200000,2000000,10000000)]
    assert all(r['false']==0 for r in rows) and max(r['partner'] for r in rows[2::3])<.01
    print(json.dumps(rows,indent=2))
