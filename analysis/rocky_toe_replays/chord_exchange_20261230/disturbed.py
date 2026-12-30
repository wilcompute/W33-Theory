"""Finite, off-equilibrium tests. Freeze the normalizations at the start of each experiment."""
from dual import model,np,json
from scipy.integrate import solve_ivp

def run(n,seed,amplitude,k):
    X,w,l,H,_=model(n,seed)
    i,j=w.E.T
    A=np.eye(n)[i]+np.eye(n)[j]
    D=np.eye(n)[i]-np.eye(n)[j]
    rng=np.random.default_rng(31)
    z=l*(1+amplitude*rng.normal(size=w.m))
    a=z.mean()
    p=A*np.tan(z[:,None]/2)
    mass=-p.T@(w.second(z)@p).sum(1)
    assert np.min(mass)>0
    L=(D.T@D)*np.outer(mass.mean()/mass,mass.mean()/mass)
    def rhs(t,y):
        g=w.gap(y)
        P=A*np.tan(y[:,None]/2)
        return a*g-(k/a)*(P@(L@(P.T@g)))
    sol=solve_ivp(rhs,[0,18],z,first_step=1e-6,method='Radau',atol=1e-11,rtol=1e-9,t_eval=[0,.1,1,5,18])
    assert sol.success
    gaps=[float(abs(w.gap(y)).max()) for y in sol.y.T]
    assert gaps[-1]<1e-7
    return dict(n=n,seed=seed,amplitude=amplitude,k=k,max_gaps=gaps)
if __name__=='__main__':
    print(json.dumps([run(18,1,.01,k) for k in (.5,10,100)],indent=2))
