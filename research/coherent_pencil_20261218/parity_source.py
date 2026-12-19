"""Adaptive Tao tapping with two additional nondemolition parity checks."""
import numpy as np,math,json
from scipy.optimize import minimize_scalar
import tao_source as source
source.patterns()
def policy(T,eta,surv):
    # Value conditioned on having lost no photons so far, four minus d remain to detect.
    V=np.zeros((T+1,5));V[:,4]=1
    tap=np.zeros_like(V)
    for i in range(1,T+1):
        for d in range(3,-1,-1):
            n=6-d
            def score(t):
                return sum(math.comb(n,j)*(t*eta)**j*((1-t)*surv)**(n-j)*V[i-1,d+j] for j in range(5-d))
            r=minimize_scalar(lambda t:-score(t),bounds=(0.,1.),method='bounded')
            tap[i,d]=r.x;V[i,d]=-r.fun
    return tap,V[T,0]
def run(T,eta,surv,err):
    tap,objective=policy(T,eta,surv)
    live={(6,0):1.};stop=np.zeros(3)
    for i in range(T,0,-1):
        new={}
        for (n,d),p in live.items():
            a=tap[i,d]*eta;b=(1-tap[i,d])*surv
            for j in range(5-d):
                for m in range(n-j+1):
                    w=p*math.comb(n,j)*math.comb(n-j,m)*a**j*b**m*max(0,1-a-b)**(n-j-m)
                    if j+d==4:stop[m]+=w
                    elif m>=4-d-j:new[m,d+j]=new.get((m,d+j),0)+w
        live=new
    assert np.isclose(stop[2],objective)
    a,b,c=source.weighted
    # Actual survivors after losses in unmonitored dump ports.
    probs=np.array([stop[0]*a+stop[1]*(1-eta)*(a-b)+stop[2]*(1-eta)**2*(a-2*b+c),
                    stop[1]*b+stop[2]*(1-eta)*2*(b-c),stop[2]*c])
    def check(e):
        v=probs*np.array([e**2,e*(1-e),(1-e)**2])
        return dict(kept=v.sum(),fidelity=v[2]/v.sum())
    return dict(T=T,eta=eta,survival=surv,first_tap=tap[T,0],survivors=probs.tolist(),
        raw_fidelity=probs[2]/sum(probs),perfect=check(0),error=err,noisy=check(err),
        triple=check(3*err**2-2*err**3))
if __name__=='__main__':
    print(json.dumps([run(T,e,s,.01) for T,e,s in [(1,1,1),(10,1,1),(100,1,1),(100,.95,.998),(100,.85,.995)]],indent=2))
