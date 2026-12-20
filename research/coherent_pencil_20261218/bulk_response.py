"""Wall source Green function with two reflecting regulators and a nonlinear diagnostic."""
import numpy as np,json
from scipy.integrate import solve_ivp,quad
def f(y):return np.exp(-np.tanh(y)**2)/np.cosh(y)**4
def run():
    norm=2*quad(f,0,30)[0]
    rows=[]
    for L in [1.,1.5,2.,2.5,3.]:
        tail=2*quad(f,L,30)[0]/norm
        # Ratio to massless pole 1/(norm p^2), Neumann vs Dirichlet.
        val=[]
        for p in [.01,.1,1,5]:
            def rhs(y,v):
                # angle atan(-f^2 a'/(p^2 a))
                return p*p*np.sin(v)**2/f(y)**2-f(y)*np.cos(v)**2
            sol=solve_ivp(rhs,[L,0],[0,np.pi/2],method='Radau',rtol=2e-9,atol=1e-13)
            assert sol.success
            G=norm/(2*np.tan(sol.y[:,-1]))
            val.append([p,*G.tolist()])
        # uniform gauge zero mode: energy density in a proper orthonormal frame ~1/f
        # displacement A(y)->A(y+eta): absolute integrated linear fractional weight
        rows.append(dict(L=L,tail=tail,local_energy_ratio=1/f(L),green=val))
    assert abs(rows[-1]['green'][0][1]-1)<.001
    return dict(norm=norm,rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))