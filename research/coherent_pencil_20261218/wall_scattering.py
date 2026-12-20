"""Outgoing gauge and tensor waves. Half-line impedance and real-momentum spectral probes."""
import numpy as np,json
from scipy.integrate import solve_ivp
from scipy.special import hankel1
from scipy.optimize import minimize_scalar
def response(m,g,spin,end=10.):
    k=2*g/9
    def A(y):return -g*(2*np.logaddexp(y,-y)-2*np.log(2)+.5*np.tanh(y)**2)/9
    def warp(y):return -g/3*(np.tanh(y)-np.tanh(y)**3/3)
    # u''+D u'+m^2 exp(-2A) u=0. Tail u ~ z^nu H_nu(m z).
    nu=2 if spin==2 else 1+2/k
    x=m*np.exp(-A(end))/k
    ini=k*x*hankel1(nu-1,x)/hankel1(nu,x)
    def ode(y,r):
        D=4*warp(y) if spin==2 else 2*warp(y)-4*np.tanh(y)
        return -r*r-D*r-m*m*np.exp(-2*A(y))
    s=solve_ivp(ode,[end,0],[ini],rtol=1e-8,atol=1e-10,method='DOP853')
    assert s.success
    a=s.y[0,-1]
    return float(a.imag),float((-1/a).imag)
def run():
    rows=[]
    for g in [.5,1.,2.]:
        def op(m):return response(m,g,1)[0]
        grid=np.linspace(1.1,2.1,41)
        ws=[op(m) for m in grid]
        i=int(np.argmax(ws));assert 0<i<len(grid)-1
        b=minimize_scalar(lambda m:-op(m),bounds=(grid[i-1],grid[i+1]),method='bounded')
        peak=-b.fun
        check=response(b.x,g,1,12)[0]
        assert abs(check/peak-1)<1e-4
        rows.append(dict(g=g,mass=float(b.x),odd=peak,at_edges=[ws[0],ws[-1]],even=response(b.x,g,1)[1]))
    low=[[m,response(m,1.,2)[1]] for m in [.1,.03,.01,.003,.001]]
    from scipy.integrate import quad
    N=2*quad(lambda x:np.exp(-(4*(np.logaddexp(x,-x)-np.log(2))+np.tanh(x)**2)/9),0,np.inf)[0]
    k=2/9;limit=np.pi/(2*k**3*N**2)
    assert abs(low[-1][1]/limit-1)<.001
    return dict(limit=limit,static_ratio=1/(2*k**3*N),odd_scan=rows,tensor_even=low)
if __name__=='__main__':print(json.dumps(run(),indent=2))