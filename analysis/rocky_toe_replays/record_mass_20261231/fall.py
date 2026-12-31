"""Thin test packet as a perturbation of spherical record mass. No self force."""
from scipy.integrate import solve_ivp
import numpy as np,json
from pathlib import Path
def fall(M,mu):
    # Exterior. Coordinate momentum p, polar-areal time at infinity.
    R=80*M
    def rhs(t,y):
        r,p,tau=y
        N=1-2*M/r
        E=np.sqrt(N*mu**2+N*N*p*p)
        return N*N*p/E,-M*(mu**2+2*N*p*p)/(r*r*E),N*mu/E
    def arrival(t,y):return y[0]-R/2
    arrival.terminal=True
    sol=solve_ivp(rhs,[0,2000*M],[R,0.,0.],method='DOP853',events=arrival,rtol=1e-12,atol=1e-14*mu)
    assert sol.status==1
    r,p,tau=sol.y
    N=1-2*M/r
    E=np.sqrt(N*mu**2+N*N*p**2)
    exact=np.sqrt(R**3/(2*M))*(np.pi/4+.5)
    assert abs(tau[-1]/exact-1)<1e-10
    return dict(mu=mu,coordinate=sol.t[-1],proper=tau[-1],relative_error=tau[-1]/exact-1,
                energy_drift=float(max(abs(E/E[0]-1))))
if __name__=='__main__':
    # Use the charge-matched compact branch. The test replaces its tail by a vacuum.
    M=json.loads(Path(__file__).with_name('family.json').read_text())['pair'][1]['ADM']
    print(json.dumps([fall(M,m) for m in (1e-7,1e-5,.001)],indent=2))
