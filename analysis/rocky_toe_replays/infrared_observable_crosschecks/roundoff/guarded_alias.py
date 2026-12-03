"""Outward-rounded alias ceilings from the agreed strip majorant."""
import math
from mpmath import iv
iv.dps=40
for q,n,gap,delta in [
    (1,28,14.,.96875),(-4,46,8.,.5859375),(2,32,11.,.775390625),
    (-3,36,10.,.71484375),(6,106,3.59375,.28125)]:
    g=gap-42*(iv.exp(iv.mpf(delta)/4)-1)
    assert g.a>0
    r=64+q
    M=4*iv.pi*r*(1+iv.sqrt(2)*42/g)*(iv.sqrt(2)*42**2*iv.exp(iv.mpf(delta)/4)/(4*g*g))**2
    rho=iv.exp(-n*iv.mpf(delta))
    alias=4*M*rho/(1-rho)**2
    bound=math.nextafter(float(alias.b),math.inf)
    print(q,'grid',n,'real floor',gap,'strip half-width',delta,'alias upper',bound)
    assert bound < .5
