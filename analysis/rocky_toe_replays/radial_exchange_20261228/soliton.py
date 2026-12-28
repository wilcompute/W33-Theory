from shoot import rhs
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import numpy as np,json

def run(b,R=50):
    eps=.001
    c=b*b*(3-8*b)/10
    y=[2*b*b*eps**3,1-b*eps**2+c*eps**4,-2*b*eps+4*c*eps**3,4*b*b*eps**2]
    def stop(t,z): return min(2-abs(z[1]),1-2*z[0]/t-.001)
    stop.terminal=True
    sol=solve_ivp(rhs,[eps,R],y,rtol=2e-11,atol=1e-13,method="DOP853",events=stop,dense_output=True)
    m,w,p,l=sol.y[:,-1]
    return w+1+p*sol.t[-1],sol
def solution(R):
    b=brentq(lambda b:run(b,R)[0],.453,.454,xtol=1e-14)
    _,s=run(b,R)
    assert s.t[-1]==R
    r=np.geomspace(.001,R,40001)
    m,w,p,l=s.sol(r)
    W=l[-1]-l
    I=(p**2+.5*((1-w*w)/r)**2)*np.exp(-W)
    from scipy.integrate import simpson
    def avg(x): return simpson(I*x,x=r)/simpson(I,x=r)
    assert abs(m[-1]-simpson(I,x=r))<1e-7
    nodes=int(np.count_nonzero(w[1:]*w[:-1]<0))
    assert nodes==1
    return dict(R=R,b=b,mass=m[-1],minimum_N=min(1-2*m/r),nodes=nodes,
                virial=avg(2*W-1),log_scale_hessian=avg((2*W-1)**2-4*W))
if __name__=='__main__':
    records=[solution(R) for R in (40,80,160,320)]
    assert abs(records[-1]['virial'])<1e-5
    print(json.dumps(records,indent=2))
