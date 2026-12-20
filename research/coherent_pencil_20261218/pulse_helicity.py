"""Vacuum production by a finite theta step in conformal time, in the absence of a plasma."""
import numpy as np,json
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq

def number(x,b):
    # b absorbs the anomaly coefficient. b>0 lowers the oscillator frequency.
    u=.25-x*b/2
    if u>=0:
        c=np.sin(np.pi*(x*b/2)/(.5+np.sqrt(u)))
    else:c=np.cosh(np.pi*np.sqrt(-u))
    return float((c/np.sinh(np.pi*x))**2)

def check(x,b):
    def rhs(s,y):return [y[1],-(x*x-b*x/2/np.cosh(s)**2)*y[0]]
    sol=solve_ivp(rhs,[-18,18],np.array([1,-1j*x]),rtol=2e-11,atol=1e-13,method='DOP853')
    a,v=sol.y[:,-1]
    return float(abs(a+v/(1j*x))**2/4)

def yield_h(b):
    return quad(lambda x:x*x*(number(x,b)-number(x,-b))/(2*np.pi**2),0,50,epsabs=1e-19,epsrel=1e-9)[0]
def run():
    errors=[]
    for x in [.1,.5,1,2]:
        for b in [.022,-.022,1,-1,5,-5,30]:
            a=number(x,b);v=check(x,b)
            assert np.isclose(a,v,rtol=1e-6,atol=1e-13)
            errors.append(abs(a-v)/max(1,a))
    alpha=1/90
    b=2*alpha
    m=1e9;TR=3e5
    need=4*4.62e-7*(2.435e18)**2/(TR*m)
    critical=brentq(lambda t:np.log(yield_h(t)/need),5,70)
    energy=quad(lambda x:x**3*(number(x,critical)+number(x,-critical))/(2*np.pi**2),0,50)[0]
    budget=3*(2.435e18/m)**2
    # Abelian Berry one-form on a spatial S3 pulled into S7,
    # z=(cos u z1,cos u z2,sin u,0). Normalization |integral a da|/(4 pi^2).
    twist=[]
    for u in np.linspace(0,np.pi/2,5):
        twist.append(float(quad(lambda t:2*np.cos(u)**4*np.sin(t)*np.cos(t),0,np.pi/2)[0]))
    return dict(energy_fraction=energy/budget,mean_k_over_m=energy/need,max_scaled_error=max(errors),one_turn=yield_h(b),half_turn=yield_h(b/2),
                benchmark_need=need,b_required=critical,turns_required=critical/b,unwinding=twist)
if __name__=='__main__':print(json.dumps(run(),indent=2))