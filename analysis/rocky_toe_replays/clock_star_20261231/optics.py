"""Blind inverse from radial and angular optical records. Units c=R=1."""
import numpy as np
from scipy.integrate import solve_ivp,cumulative_simpson
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
import json

def star(r,c,a):
    x=r*r
    h=1-c*x*(1+a-a*x)
    if a==0:
        u=(3*np.sqrt(1-c)-np.sqrt(h))/2
    else:
        k=np.sqrt(c*a)/2
        q=np.sqrt(4*c*a-c*c*(1+a)**2)
        f=lambda z:np.arcsinh((2*c*a*z-c*(1+a))/q)/2
        phase=f(x)-f(1)
        u=np.sqrt(1-c)*np.cos(phase)+c/(4*k)*np.sin(phase)
    return u,h

def inverse(T,B):
    f=CubicSpline(T,B)
    slope=f(T[-1],1)
    U=(slope+np.sqrt(slope*slope+3))/3
    y=1/U
    z=-(1-U*U)/(2*B[-1]*U**2)-slope*y/(2*B[-1])
    def rhs(t,v):
        b=f(t);d=f(t,1)
        return [v[1]+d*v[0]/(2*b),d*v[1]/(2*b)+(.5+.25*d*d)*v[0]/b**2]
    sol=solve_ivp(rhs,(T[-1],T[0]),[y,z],t_eval=T[::-1],rtol=2e-11,atol=2e-12,
                  max_step=(T[-1]-T[0])/(len(T)-1),method='DOP853')
    assert sol.success
    Y,Z=sol.y[:,::-1]
    return 1/Y,B/Y,(f(T,1)/2-B*Z/Y)**2

def experiment(n,a,c,noise=0):
    r=np.linspace(.05,1,n+1)
    u,h=star(r,c,a)
    T=cumulative_simpson(1/(u*np.sqrt(h)),x=r,initial=0)
    B=r/u
    noisy=B*(1+noise*np.random.default_rng(42).normal(size=len(B)))
    U,R,H=inverse(T,noisy)
    err=lambda v,w:float(np.max(np.abs(v/w-1)))
    # A nonconstant conformal change with unchanged boundary value and slope.
    scale=1+.08*(1-r**2)**2
    assert np.allclose((r*scale)/(u*scale),B)
    return dict(n=n,a=a,c=c,noise=noise,lapse=err(U,u),radius=err(R,r),h=err(H,h),
                competing_clock=err(scale*u,u),surface=float(U[-1]))

def run():
    rows=[experiment(n,a,c) for a in (0,1.5) for c in (.1,.5,.7) for n in (32,128,512)]
    assert max(t['lapse'] for t in rows if t['n']==512)<1e-6
    return dict(rows=rows,noisy=[experiment(128,1.5,.5,q) for q in (1e-9,1e-7,1e-5)],
                critical=[brentq(lambda c:star(0.,c,a)[0],.5,.9) for a in (0,1.5)])
if __name__=='__main__':print(json.dumps(run(),indent=2))
