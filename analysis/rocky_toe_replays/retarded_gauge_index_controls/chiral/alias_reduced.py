"""Directed full-torus trapezoid truncation ceilings."""
import math
from mpmath import iv
iv.dps=40
for q,N,gap,delta in [(1,28,14.,.96875),(-3,36,10.,.71484375),(2,26,11.,.73046875)]:
    D=iv.mpf(delta)
    g=gap-42*(iv.exp(D/4)-1)
    assert g.a>0
    r=64+q
    M=4*iv.pi*r*(1+iv.sqrt(2)*42/g)*(iv.sqrt(2)*42**2*iv.exp(D/4)/(4*g*g))**2
    rho=iv.exp(-N*D)
    A=4*M*rho/(1-rho)**2
    print(q,N,math.nextafter(float(A.b),math.inf))
