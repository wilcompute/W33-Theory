"""Independent continuum radial Kirchhoff quadrature, valid before torus images."""
from math import comb,factorial
import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre
from sympy import symbols,Function,sqrt,diff,lambdify
from staggered_tidal import RADIUS,DURATION,X,TIMES,g
x,y,z,r=symbols("x y z r",real=True)
rad=sqrt(x*x+y*y+z*z)
f=Function("f")
def dyz(q): return diff(q,y,2)-diff(q,z,2)
eq=-dyz(2*diff(f(rad),x,2)+diff(f(rad),y,2)+diff(f(rad),z,2))/4
jets=symbols("q0:5")
# Replace Subs(Derivative(f(_xi), (_xi,k)), _xi, rad) by independent radial jets.
from sympy import Subs
eq=eq.xreplace({S:jets[S.expr.derivative_count] for S in eq.atoms(Subs)}).subs(f(rad),jets[0])
calc=lambdify([x,y,z,*jets],eq,"numpy")

rr=np.linalg.norm(X)
# Other periodic images are strictly beyond the largest tested time plus source radius.
assert 1-max(map(abs,X))>max(TIMES)+RADIUS
def source(a):
    return np.exp(1-1/(1-(a/RADIUS)**2)) if a<RADIUS else 0.
norm=quad(lambda w:4*np.pi*w*w*source(w),0,RADIUS,epsabs=3e-15)[0]
P,W=roots_legendre(104)
def integrate_jets(t):
    ends=sorted(set([-RADIUS,0.,RADIUS]+[q for q in [t-rr,t-rr-DURATION] if abs(q)<RADIUS]))
    J=np.zeros(5)
    for a,b in zip(ends,ends[1:]):
        v=a+(b-a)*(P+1)/2
        zeta=(t-rr-v)/DURATION
        weights=(b-a)*W/2*np.array([quad(lambda w:w*source(w)/norm,abs(w),RADIUS,epsabs=3e-13)[0] for w in v])
        for k in range(5):
            J[k]+=weights@np.where((zeta>0)&(zeta<1),g.deriv(k)(zeta)/DURATION**k,0.)
    # Q(r,t)=1/(2r) int_{-radius}^{+radius} I(v)g(t-r-v)dv.
    return [(-1)**k/2*sum(comb(k,j)*factorial(k-j)/rr**(k-j+1)*J[j] for j in range(k+1)) for k in range(5)]
for t in TIMES:
    print(f"{t:.3f} {calc(*X,*integrate_jets(t)):+.10e}")
