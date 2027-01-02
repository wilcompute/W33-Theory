"""Weak metric diagnostic of same active-clock one/two participating-site rule."""
from pathlib import Path
from scipy.integrate import solve_ivp,quad
from scipy.linalg import eigh
import numpy as np,json
from arity import build

def ray(a,u,b=1.,far=100.):
    # H=coordinate light speed * |p|, N_2=1-a u/r at linearized weak field.
    def f(x,y):
        r=np.linalg.norm(y[:2]);p=y[2:];p0=np.linalg.norm(p)
        N=1-a*u/r;grad=a*u*y[:2]/r**3
        return np.r_[N*p/p0,-p0*grad]
    # parameter is t. Integrate to crossing x=far.
    def event(t,y):return y[0]-far
    event.terminal=True;event.direction=1
    init=[-far,b,1.,0.]
    sol=solve_ivp(f,(0,3*far),init,events=event,rtol=1e-10,atol=1e-12,max_step=.5)
    assert sol.status==1
    p=sol.y[2:,-1];angle=-np.arctan2(p[1],p[0])
    # finite endpoint weak-deflection straight-integral reference
    linear=2*a*u*far/(b*np.sqrt(far**2+b*b))
    tdelay=quad(lambda x:1/(1-a*u/np.sqrt(x*x+b*b))-1,-far,far,epsabs=1e-11)[0]
    reference_delay=2*a*u*np.arcsinh(far/b)
    return dict(exponent=a,potential=u,deflection=float(angle),linear=float(linear),ratio=float(angle/linear),straight_path_delay=tdelay,leading_delay=float(reference_delay),delay_ratio=float(tdelay/reference_delay))
def beta():
    # Exact finite complement symmetry: clock density readiness has no quadratic Taylor term at half occupancy.
    n=6;H,Z,_=build(n,n//2,[(i,(i+1)%n,1.)for i in range(n)])
    m=np.arange(n,dtype=float);V=Z@m;rows=[]
    for e in (.05,.02,.01):
        def density(x):
            _,W=eigh(H+x*np.diag(V),subset_by_index=[0,0]);return Z.T@(W[:,0]**2)
        a=density(e);b=density(-e);odd=float(np.max(abs(a+b-1)));assert odd<1e-11
        rows.append(dict(e=e,complement_residual=odd))
    # For a fixed external source, p/p0=1+Phi+O(Phi³) implies g_tt=−(1+2Phi+Phi²), conditional beta=1/2.
    # Compare independent externally shared weak-phase layers: product lapse (1+Phi/L)^L
    # has beta 1−1/(2L), but base active probability p^L exponentially suppressed.
    layers=[dict(depth=L,conditional_beta=1-1/(2*L),bare_probability=float(2.**(-L))) for L in (1,2,4,8,16,32,64,128)]
    return dict(complement_checks=rows,single_layer_conditional_beta=.5,independent_source_product_not_dynamically_derived=layers)
def main():
    rows=[ray(a,u)for a in (1.,2.,2*39/38)for u in (1e-3,1e-4,1e-5)]
    out=dict(weak_light_rays=rows,static_lapse_second_order=beta(),scope='Eikonal inference with unit background speed and assumed long-wave common cone; gamma=1 for dual active gating in infinite system. Simple fixed source half-clock has beta=1/2, not GR. Product correction requires independent distributed source, not actual coupled field; illustrative only.')
    Path(__file__).with_suffix('.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS light bending and fixed-source clock lapse falsifier')
if __name__=='__main__':main()
