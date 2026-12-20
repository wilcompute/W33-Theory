"""Simultaneous scalar-background realization of tensor, gauge and fermion zero profiles."""
import numpy as np,json
from scipy.integrate import quad
def run():
    rows=[]
    for g in [9,18,27]:
        n=g//9;k=2*g/9
        y=np.linspace(-4,4,1001);t=np.tanh(y)
        A=-n*(2*np.log(np.cosh(y))+t*t/2)
        warp=-g*(t-t**3/3)/3
        q=-t;norm=(1+t*t)/2
        W=(norm-1.5)*q-q**3/6
        Y=g*W/2
        f=((1-t*t)**2*np.exp(-t*t))**n
        assert np.allclose(Y,-1.5*warp)
        assert np.allclose(f/np.exp(2*A),1)
        # Canonical potentials in units exp(2A).
        d=-g*(1-t*t)**2/3
        U=1.5*d+3.75*warp**2
        F=Y**2-warp*Y-g/2*(1-t*t)**2
        assert np.allclose(U,F)
        total=quad(lambda u:(1-u*u)**(2*n-1)*np.exp(-n*u*u),-1,1)[0]
        # singlet offset set equal to raw degree of the score-four shell
        lam=np.array([-6,-2,0,2,6]);dim=np.array([1,9,4,9,1])
        shifts=k*(lam-2)
        keep=abs(shifts)<k
        assert sum(dim[keep])==9
        rows.append(dict(g=g,norm=total,max_error=float(max(abs(U-F))),kept=lam[keep].tolist(),
                         asymptotic_mass=g/3,threshold=g/9))
    return rows
if __name__=='__main__':print(json.dumps(run(),indent=2))