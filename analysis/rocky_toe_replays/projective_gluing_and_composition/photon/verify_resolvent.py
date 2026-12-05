"""Two-resolvent line criterion and finite-detuning sanity checks."""
import json
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad

a,d=1.,1.
def defect(m, nxt):
    return m/(1+d*m)-nxt

def measure(w,h,g,D,N=70):
    q=np.diag(np.sqrt(np.arange(1,N)/(2*w)),1)
    q=q+q.T
    xx,O=eigh(q)
    phase=(O*np.exp(2j*g*w*xx))@O.T
    flip=D/2*np.eye(N)+h*phase
    H0=np.diag(w*(np.arange(N)+.5))
    e,V=eigh(np.block([[H0,-flip],[-flip.conj().T,H0]]))
    E=e[1:]-e[0]
    mu=np.abs(V[:,1:].conj().T@np.kron(np.eye(2),q)@V[:,0])**2*2*E
    assert abs(sum(mu)-1)<2e-10
    u=1/((E/w)**2+a)
    m=mu@u
    out=defect(m,mu@(u/(1+d*u)))
    stable=d/(1+d*m)**2*(mu@((u-m)**2/(1+d*u)))
    assert abs(out-stable)<2e-9
    v=mu@(u-m)**2
    assert stable*(1+d*m)**2/d<=v+1e-13
    assert stable*(1+d*m)**2*(1+d/a)/d>=v-1e-13
    return dict(omega=w,h=h,F_a=float(m),F_a_plus_d=float(mu@(u/(1+d*u))),
                defect=float(stable),defect_over_omega2=float(stable/w**2),
                defect_over_h2omega2=float(stable/(h*w)**2))
def continuum():
    # Uniform x² in [1,1+δ] obeys every Gaussian and upper m3 test.
    delta=.35
    f=lambda s:quad(lambda y:1/(y+s),1,1+delta,epsabs=1e-13)[0]/delta
    pole_x2=1/f(a)-a  # exactly matches one of the Euclidean samples
    assert 1<=pole_x2<=1+delta
    assert all(f(s)<=1/(1+s) and 1/(pole_x2+s)<=1/(1+s)
               for s in (0,.2,1,8))
    gap=defect(f(a),f(a+d))
    assert gap>0 and abs(defect(f(a),1/(pole_x2+a+d)))<1e-12
    return dict(delta=delta,continuum_interval_x2=[1,1+delta],
                matched_pole_x2=pole_x2,shared_F_a=f(a),pure_line_defect=0,
                continuum_defect=gap)
if __name__=='__main__':
    print(json.dumps(dict(continuum=continuum(),checks=[measure(w,h,.37,4)
                 for h in (.06,.3,.8) for w in (.08,.16,.32,.64)]),indent=2))
