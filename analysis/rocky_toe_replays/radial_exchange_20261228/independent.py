import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
def trial(a,R):
    H=2.
    eps=1e-7
    V=(a*a-1)**2
    p=a*(a*a-1)/(H-V/H)
    def f(r,y):
        m,w,u,S=y
        N=1-2*m/r
        v=u/(N*S)
        return [N*v*v+.5*((1-w*w)/r)**2,v,S*w*(w*w-1)/r**2,2*S*v*v/r]
    def stop(r,y): return 2-abs(y[1])
    stop.terminal=True
    sol=solve_ivp(f,(H+eps,R),[1+eps*V/8,a+p*eps,eps*a*(a*a-1)/4,1+eps*p*p],events=stop,rtol=2e-10,atol=1e-12)
    m,w,u,S=sol.y[:,-1]
    return w+1+sol.t[-1]*u/((1-2*m/sol.t[-1])*S),m,1/S
for R in (80,160,320,640):
    a=brentq(lambda a:trial(a,R)[0],.3,.4)
    print(R,a,trial(a,R),flush=True)
