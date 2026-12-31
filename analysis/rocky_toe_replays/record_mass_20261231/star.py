"""Stationary Bloch record with Einstein backreaction. 4 pi G f^2 = mu = 1."""
import numpy as np,json
from scipy.integrate import solve_bvp,simpson

def solve(a,X=26,tol=2e-7,profile=False):
    # x=sqrt(a) r, theta=a h, m=sqrt(a) mbar, log(sigma)=a l
    x=np.linspace(1e-4,X,501)
    def rhs(x,y,p):
        h,v,m,l=y
        r=x/np.sqrt(a);phi=a*h;u=v*a**1.5
        N=1-2*a*m/x
        w=1-a*p[0];sigma=np.exp(a*l)
        T=w*w*np.sin(phi)**2/(N*sigma**2)
        dm=r*r*(T+N*u*u+np.sin(phi)**2)/2
        dl=r*(u*u+T/N)
        dn=(2*a*m/x-2*dm)/r
        du=(1-w*w/(N*sigma**2))*np.sin(phi)*np.cos(phi)/N-(2/r+dn/N+dl)*u
        return np.array([v,du/a**2,dm/a,dl/a**1.5])
    def bc(y,z,p):
        return np.array([y[0]-1,y[1],y[2],z[3],z[0]])
    h=np.exp(-.22*x*x)
    init=np.array([h,-.44*x*h,1.7*x**3/(6+x**3),-1.4*h])
    sol=solve_bvp(rhs,bc,x,init,p=[.65],tol=tol,max_nodes=30000)
    assert sol.success,sol.message
    x=np.linspace(x[0],X,6001)
    h,v,m,l=sol.sol(x)
    r=x/np.sqrt(a);phi=a*h;u=v*a**1.5
    N=1-2*a*m/x
    w=1-a*sol.p[0];sigma=np.exp(a*l)
    assert min(h)>-1e-8 and 0<w<1 and min(N)>0
    T=w*w*np.sin(phi)**2/(N*sigma**2)
    D=N*u*u;V=np.sin(phi)**2
    rho=(T+D+V)/2;pr=(T+D-V)/2;pt=(T-D-V)/2
    I=lambda z:simpson(z*r*r,x=r)
    M=m[-1]*np.sqrt(a)
    Q=I(w*V/(N*sigma))
    K=I(sigma*(rho+pr+2*pt))
    E=I(rho/np.sqrt(N))
    lapse=np.sqrt(N)*sigma
    # shape derivative of the on-shell matter action under a constant fractional lapse shift
    def lag(b):
        return I(sigma*(T/(1+b)-(D+V)*(1+b))/2)
    P=-(lag(1e-5)-lag(-1e-5))/2e-5
    ret=dict(a=a,omega=w,ADM=M,Komar=K,charge=Q,binding=Q-M,proper=E,
             central_lapse=lapse[0],pressure_share=I(sigma*(pr+2*pt)),bare_lapse=P,
             stress_residual=abs(K-(2*w*Q-I(sigma*V))),outer_slope=abs(v[-1]))
    weights=w*V/(N*sigma)
    ret.update(record_mass=Q*(2*w-I(weights*lapse**2)/Q/w),clock_second_moment=I(weights*lapse**2)/Q,
               pressure_fraction=(M-P)/M)
    assert abs(K-M)<2e-7 and abs(ret["record_mass"]-M)<2e-7
    if profile:return r,phi,u,w*V*r*r/(N*sigma),ret
    return ret
if __name__=='__main__':
    print(json.dumps([solve(a) for a in (.025,.05,.1,.2,.3,.4,.5)],indent=2))
