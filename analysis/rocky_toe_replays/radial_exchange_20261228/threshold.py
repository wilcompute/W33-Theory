"""Horizon-free central initial condition, localized one-parameter trial data."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,minimize_scalar
import json

def radial(a):
    # x=r/a, w=(1-x^2)/(1+x^2), m(0)=0, N=1-2m/r
    def rhs(x,y):
        return [(3-4*y[0]/(a*x))*8*x*x/(a*(1+x*x)**4)]
    sol=solve_ivp(rhs,[1e-7,30],[0.],rtol=1e-11,atol=1e-13,method='DOP853',dense_output=True)
    def N(x):
        return 1-2*sol.sol(x)[0]/(a*x)
    lo=minimize_scalar(N,bounds=(.01,6),method='bounded',options=dict(xatol=1e-11))
    return N,lo.x,lo.fun

def discrete(a,n):
    r=np.linspace(0,4*a,n+1)
    w=(a*a-r*r)/(a*a+r*r)
    t=(r[:-1]+r[1:])/2
    J=np.diff(w)**2/np.diff(r)
    V=(1-((w[:-1]+w[1:])/2)**2)**2*np.diff(r)/(2*t*t)
    E=np.exp(-2*J/t)
    m=0.
    minimum=1.
    for u,v,z,boundary in zip(t,V,E,r[1:]):
        m+=(u/2-m-v/2)*(1-z)+v
        minimum=min(minimum,1-2*m/boundary)
    return minimum

if __name__=='__main__':
    a=brentq(lambda a:radial(a)[2],.4,3)
    N,x,val=radial(a)
    r=x*a
    assert abs(r-4*x*x/(1+x*x)**2)<1e-6
    rows=[]
    for z in (2*a,1.1*a,a,.95*a,.8*a):
        F,y,m=radial(z)
        roots=[z*brentq(F,l,h) for l,h in [(1e-5,y),(y,20)]] if m < -1.e-9 else []
        rows.append(dict(a=z,N_min=m,formal_roots=roots))
    vals=[brentq(lambda a:discrete(a,n),.4,3) for n in [128,512,2048,8192]]
    assert abs(vals[-1]-a)<1e-5
    print(json.dumps(dict(a_star=a,r_star=r,area=4*np.pi*r*r,critical_scales=vals,scan=rows),indent=2))
