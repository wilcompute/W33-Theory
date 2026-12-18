"""Time-symmetric Hamiltonian constraint sourced by a Gaussian massless scalar, G=1."""
from scipy.integrate import solve_ivp
from scipy.linalg import solve_banded
from pathlib import Path
import numpy as np,json
def solve(amplitude):
    # In compactified isotropic coordinates u=r psi. u''=-pi phi'^2 u.
    potential=lambda r:np.pi*(2*amplitude*r*np.exp(-r*r))**2
    ref=solve_ivp(lambda r,z:[z[1],-potential(r)*z[0]],[0,8],[0,1],rtol=1e-12,atol=1e-14,dense_output=True)
    value,slope=ref.y[:,-1]
    assert slope>0
    mass=2*(value/slope-8)
    tests=[]
    for n in (128,256,512,1024):
        h=8/n
        r=h*np.arange(1,n+1)
        p=potential(r)
        band=np.zeros((3,n))
        band[0,1:]=band[2,:-1]=1
        band[1]=-2+p*h*h
        band[1,-1]=-1
        rhs=np.zeros(n);rhs[-1]=-h
        u=solve_banded((1,1),band,rhs)
        psi=u/r
        assert psi.min()>.999999
        m=2*(u[-1]-8)
        # Source integral from the constraint.
        integral=2*h*np.sum(r*p*u)
        assert abs(m-integral)<1e-7
        # N=1 at the initial instant. q=psi^6 and D=psi^2.
        tests.append(dict(n=n,mass=m,error=abs(m-mass),integral=integral,central_coordinate_speed=psi[0]**-2,min_expansion=float(np.min(2*np.gradient(u,h)/psi-1))))
    if amplitude:assert 3.9<tests[-2]['error']/tests[-1]['error']<4.1
    return dict(amplitude=amplitude,mass=mass,tests=tests)
out=[solve(a) for a in (0,.1,.25,.4,.55,.65)]
for row in out:print(row['amplitude'],row['mass'],row['tests'][-1])
Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
