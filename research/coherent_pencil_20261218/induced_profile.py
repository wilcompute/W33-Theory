"""Coincident heat kernels of three reflectionless transverse Hamiltonians."""
import numpy as np,json
from scipy.linalg import eigh_tridiagonal
from scipy.special import erf
from scipy.integrate import quad

def run():
    rows=[]
    for h in [.08,.04,.02]:
        x=np.arange(-12+h,12,h); w=1/np.cosh(x)**2
        s=np.array([.08,.3,1,3])
        D=[]
        for l in range(3):
            E,V=eigh_tridiagonal(2/h**2+4-l*(l+1)*w,np.full(len(x)-1,-1/h**2))
            D.append((V**2)@np.exp(-np.outer(E,s))/h)
        F=erf(2*np.sqrt(s))-2*np.exp(-3*s)*erf(np.sqrt(s))
        mixed=D[2]-3*D[1]+2*D[0]
        analytic=.75*w[:,None]**2*F
        err=np.max(abs(mixed-analytic),axis=0)
        rows.append(dict(step=h,max_error=err.tolist()))
    assert max(err)<.002
    samples=[]
    for m in [.05,.3,1,3,10]:
        fun=lambda t:np.exp(-m*m*t)*(erf(2*np.sqrt(t))-2*np.exp(-3*t)*erf(np.sqrt(t)))/t
        v=quad(fun,0,np.inf,epsabs=1e-11)[0]
        assert np.isclose(v,2*np.arcsinh(2/m)-4*np.arcsinh(1/np.sqrt(m*m+3)))
        samples.append([m,v])
    rho=.5*w
    odd=np.tanh(x)
    assert abs(h*rho@odd)<1e-10
    assert np.isclose(h*(.75*w*w)@(odd**2),.2)
    return dict(mesh=rows,proper_time=samples,odd_response=[0,.2])
if __name__=='__main__':print(json.dumps(run(),indent=2))