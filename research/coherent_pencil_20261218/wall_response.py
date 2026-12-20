"""Euclidean current response on the warped wall by outward flux matching."""
import numpy as np,json
from scipy.integrate import solve_ivp,quad

def run():
    g=1.;k=2*g/9
    def A(x):return -g*(2*np.logaddexp(x,-x)-2*np.log(2)+.5*np.tanh(x)**2)/9
    def response(p,floor,kind,cut):
        # Y=-e^(2A) f u'/u is positive for a decaying solution.
        # Match to the decaying WKB branch deep in the AdS tail.
        end=(np.log(cut/p)+.2)/k
        def f(x):
            if kind=='tensor':return np.exp(2*A(x))
            return 1/np.cosh(x)**4+floor
        def rhs(x,v):
            # integrate log(Y) toward the source
            return np.exp(v-2*A(x))/f(x)-p*p*f(x)*np.exp(-v)
        ini=np.log(p)+A(end)+np.log(f(end))
        sol=solve_ivp(rhs,[end,0],[ini],rtol=2e-9,atol=1e-11,method='Radau')
        assert sol.success
        return float(2*np.exp(sol.y[0,-1])/p**2)
    rows=[]
    for p in [1,.1,.01,1e-4,1e-6,1e-8]:
        rows.append([p,response(p,0,'tensor',18),response(p,0,'gauge',18),response(p,.01,'gauge',18)])
    assert abs(rows[-1][1]-2*quad(lambda x:np.exp(2*A(x)),0,np.inf)[0])<1e-5
    assert abs(rows[-1][2]-4/3)<1e-5
    slope=(rows[-1][3]-rows[-2][3])/np.log(100)
    assert abs(slope-2*.01/k)<1e-5
    assert abs(rows[-1][3]-response(1e-8,.01,'gauge',30))<1e-6
    return dict(columns=['momentum','tensor','gauge','floor_0.01'],inverse_residue=rows,log_slope=slope)
if __name__=='__main__':print(json.dumps(run(),indent=2))