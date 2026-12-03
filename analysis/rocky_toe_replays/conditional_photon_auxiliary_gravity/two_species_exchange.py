"""Opposite-charge modes and finite-density scalar-matter exchange control."""
from fractions import Fraction as Q
from math import sqrt
from scipy.integrate import solve_ivp

bp,bm=.5,-.25
def f(N,Y):
    x,p=Y
    E=-1.5-x*x/4
    return ((-3-E)*x-3*(1-x*x/6)*(bp*p+bm*(1-p)),(bp-bm)*x*p*(1-p))
sol=solve_ivp(f,(0,1),(-1,.9),rtol=1e-12,atol=1e-14)
x,p=sol.y[:,-1]; print("x,f",x,p,"exchange rates /Hrho",bp*x,bm*x)
assert abs(x+.8399865671472249)<1e-10 and abs(p-.8190049544326509)<1e-10
b=Q(1,2)
def bias(B):return (Q(3,2)-b*b)*(1+2*b*B)/((1+2*b*b)*(Q(3,2)+b*b-2*b*B))
assert [bias(v) for v in (0,-b,b)]==[Q(10,21),Q(5,27),Q(1)]
print("growth bias neutral/opposite/same",str(bias(0)),str(bias(-b)),str(bias(b)))
r=(-1+sqrt(1+48*float(b*b)))/4
print("opposite-charge compensated growing exponent",r)
ref=solve_ivp(lambda n,y:(y[1],-.5*y[1]+3*float(b*b)*y[0]),(0,1),(1,r),rtol=1e-12,atol=1e-14)
assert abs(ref.y[0,-1]-__import__('math').exp(r))<1e-11
