"""Check full x/y analytic sampling error with interval arithmetic."""
import math
from mpmath import iv
iv.dps=40
for q,N,gap,delta in [(-4,40,8.,.578125),(6,68,5.,.375)]:
    d=iv.mpf(delta)
    ge=gap-42*(iv.exp(d/4)-1)
    M=4*iv.pi*(64+q)*(1+iv.sqrt(2)*42/ge)*(iv.sqrt(2)*42**2*iv.exp(d/4)/(4*ge*ge))**2
    rho=iv.exp(-N*d)
    b=(8 if q==6 else 4)*M*rho/(1-rho)**2
    print(q,N,gap,delta,math.nextafter(float(b.b),math.inf))
