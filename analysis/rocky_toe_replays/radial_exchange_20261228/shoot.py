import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def rhs(r,y):
    m,w,p,l=y
    N=1-2*m/r
    V=(1-w*w)**2
    return np.array([N*p*p+V/(2*r*r),p,
           (w*(w*w-1)/r**2-(2*m/r**2-V/r**3)*p)/N,2*p*p/r])
def run(x,R=40,H=2,eps=1e-6,tol=1e-10):
    p=x*(x*x-1)/(H-(1-x*x)**2/H)
    init=[H/2+eps*(1-x*x)**2/(2*H**2),x+p*eps,p,eps*2*p*p/H]
    def event(r,y): return 2-abs(y[1])
    event.terminal=True
    sol=solve_ivp(rhs,(H+eps,R),init,rtol=tol,atol=tol/50,method='DOP853',dense_output=True,events=event)
    return sol
def score(x,R=40,**kw):
    s=run(x,R,**kw)
    m,w,p,l=s.y[:,-1]
    return w+1+s.t[-1]*p
if __name__=='__main__':
    for w in np.arange(.1,1,.05):
        s=run(w)
        print(w,s.y[1,-1],score(w))
