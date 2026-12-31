"""Exact link recurrence for a pair of cycle eigenphases, tested on the bank."""
import json
from bank import test,np,L
def wall(N,seed):
    r=np.random.default_rng(seed)
    theta=r.uniform(.25,.7,2*N)*np.sign(np.arange(-N,N)+.5)
    alpha=np.cos(theta)/(1+np.sin(theta))
    p=np.ones(2*N+1)
    for i in range(N,2*N):p[i+1]=alpha[i]*p[i]
    for i in range(N-1,-1,-1):p[i]=p[i+1]/alpha[i]
    C=np.cos(theta)[:,None];S=np.sin(theta)[:,None]
    worst=0
    for m in (1,3,5):
        for idx in (0,2,4,6):
            e=np.eye(8)[idx]
            z=p[:-1,None]*e+p[1:,None]*(L[m-1]@e)
            z/=np.linalg.norm(z)
            for phase in (1,-1):
                a=z*phase**np.arange(2*N)[:,None]
                b=C*a+S*(a@L[m-1].T)
                b[:,::2]=np.roll(b[:,::2],1,axis=0)
                b[:,1::2]=np.roll(b[:,1::2],-1,axis=0)
                worst=max(worst,np.linalg.norm(b-phase*a))
    return dict(half_width=N,seed=seed,residual=worst,center_weight=float(np.sum(z[N-2:N+2]**2)))
if __name__=='__main__':
    rows=[wall(n,s) for n in (12,24,48,80) for s in (1,2)]
    assert max(d['residual'] for d in rows[-2:])<1e-12
    print(json.dumps(rows,indent=2))
