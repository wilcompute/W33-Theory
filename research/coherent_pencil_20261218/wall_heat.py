"""Vacuum-subtracted 32 scalar heat traces and a separate tuned curvature moment."""
import numpy as np,json
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.special import erf

def run():
    times=np.array([.01,.04,.1,.5,1,2,4])
    rows=[]
    for h in [.06,.03,.015]:
        x=np.arange(-15+h,15,h)
        t=np.tanh(x);w=1-t*t
        def heat(v):
            E=eigh_tridiagonal(2/h**2+v+np.zeros_like(t),np.full(len(x)-1,-1/h**2),eigvals_only=True)
            return np.exp(-np.outer(E,times)).sum(0)
        f=heat(4)
        kink=heat(4-6*w)-f
        tangent=2*heat(2*t*(t+1))-heat(0)-f
        normal=2*heat(2+4*t*t-2*t)-heat(8)-f
        full=kink+9*tangent+6*normal
        exact=erf(2*np.sqrt(times))+np.exp(-3*times)*erf(np.sqrt(times))
        rows.append(dict(h=h,full=full.tolist(),kink_error=float(max(abs(kink-exact)))))
    assert rows[-1]['kink_error']<.001
    # F'=6 exp(-3s) erf(sqrt(s)). Integrate by parts to avoid cancellation.
    curvature=quad(lambda s:6*np.exp(-3*s)*erf(np.sqrt(s))/s,0,np.inf)[0]
    assert np.isclose(curvature,6*np.log(3))
    return dict(times=times.tolist(),vacuum_subtraction=rows,tuned_curvature_moment=curvature,full_leading=180/np.sqrt(4*np.pi))
if __name__=='__main__':print(json.dumps(run(),indent=2))