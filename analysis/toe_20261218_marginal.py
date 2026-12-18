"""First double zero of the areal-radius derivative in time-symmetric initial data."""
import numpy as np,json
from scipy.integrate import solve_ivp
from scipy.optimize import root
from pathlib import Path
def solve(a,r):
    return solve_ivp(lambda x,z:[z[1],-np.pi*(2*a*x*np.exp(-x*x))**2*z[0]],[0,r],[0,1],rtol=1e-11,atol=1e-13).y[:,-1]
def residual(p):
    a,r=p
    u,d=solve(a,r)
    k=np.pi*(2*a*r*np.exp(-r*r))**2
    return [2*r*d-u,d-2*r*k*u]
res=root(residual,[.68,1.2])
assert res.success
a,r=res.x
u,d=solve(a,8)
assert d>0
mass=2*(u/d-8)
areal=(solve(a,r)[0]/d)**2/r
print(a,r,areal,mass,res.fun)
Path(__file__).with_suffix('.json').write_text(json.dumps(dict(amplitude=a,isotropic_radius=r,areal=areal,ADM=mass,residual=res.fun.tolist()))+'\n')
