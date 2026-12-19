"""Distinguish selective three-channel cancellation from a blind average."""
import numpy as np,json
from pathlib import Path
from scipy.optimize import minimize_scalar
def trial(x):
    a,b,f=x[:3]
    R=np.cos(a)*np.cos(b);C=f*np.sin(a)*np.sin(b)
    def parts(t):
        t=np.asarray(t)[...,None]+np.arange(3)*2*np.pi/3
        D=R**2+C**2+2*R*C*np.cos(t)
        flux=-(R*C*np.sin(t))**2/D
        return D,flux
    ts=np.linspace(0,np.pi,3001)
    D,F=parts(ts)
    spans=[np.ptp((D**k).mean(1)) for k in [1,2,3]]
    assert max(spans[:2])<1e-12 and np.isclose(spans[2],(2*R*C)**3/2)
    def theta(power,weight,tagged=True):
        def energy(t):
            d,h=parts(t)
            return (h[0] if tagged else h.mean())+.01*(d**power@weight)
        i=np.argmin([energy(t) for t in ts])
        z=minimize_scalar(energy,method='bounded',bounds=(ts[max(0,i-1)],ts[min(i+1,len(ts)-1)]))
        return np.degrees(z.x)
    w=np.ones(3)/3
    def clock(h):
        # Equal background force, one mobile excitation in the three mediators.
        # Report the minimum near the channel-zero solution, plus its occupation.
        def solve(t):
            d,f=parts(t)
            return np.linalg.eigh(np.diag(f)-h*(np.ones((3,3))-np.eye(3)))
        def energy(t):return solve(t)[0][0]
        # Full circle follows by cyclic symmetry and reflection.
        u=np.linspace(np.pi/3,2*np.pi/3,601)
        vals=np.array([energy(t) for t in u]);k=vals.argmin()
        z=minimize_scalar(energy,method='bounded',bounds=(u[max(k-1,0)],u[min(k+1,600)]))
        assert np.isclose(energy(z.x+2*np.pi/3),z.fun)
        return dict(hop=h,angle=np.degrees(z.x),occupation=solve(z.x)[1][0,0]**2)
    return dict(clock=[clock(h) for h in [0,.0001,.001,.01]],ideal=np.degrees(np.arccos(-C/R)),single=theta(1,[1,0,0]),
        balanced=[theta(i,w) for i in (1,2,3)],imbalance=theta(1,w+[.01,-.005,-.005]),
        span=spans,blind_ratio=np.ptp(F.mean(1))/np.ptp(F[:,0]))
if __name__=='__main__':
    folder=Path(__file__).resolve().parents[2]/'data'
    print(json.dumps({i:trial(json.load(open(folder/f'toe_pass13001_threshold_{i}_0.6.json'))['split_c2_flux']['x']) for i in (12,3)},indent=2))
