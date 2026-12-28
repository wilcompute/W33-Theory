"""Frozen momentum integrals on complementary rate patches, exact counts and a finite contrast test."""
from fractions import Fraction as Q
from register import closed
import numpy as np
from math import prod
import json

def G(a,b,n):
    B=4*(a+b)
    return sum(Q(closed(k,a,b),B**(2*k+1)) for k in range(n//2+1))
for a in (Q(1,5),Q(2,3),Q(5,4),Q(7,2)):
    for b in (Q(1,1),Q(5,3)):
        for n in (0,4,10,30):
            assert G(a,b,n)/G(1/a,1/b,n)==1/(a*b)

def rates(x,n):
    # x is a list of rational squared inverse axis scales. Two pairs.
    a,b=x
    return G(a,b,n),G(1/a,1/b,n)
samples=[rates(x,6) for x in [(Q(1),Q(1)),(Q(3,2),Q(1)),(Q(2),Q(5,4))]]
# A neighboring jump can be built with products and no division.
for g,h in samples:
    for j,k in samples:
        assert (g/h)*h*j==(j/k)*k*g
# Finite-contrast lattice check with a local return ratio.
def test(n,amp):
    q=2*np.pi/n
    x=q*np.arange(n)
    u=amp*np.cos(x)
    du=-amp*np.sin(x)*np.sin(q)
    ddu=-4*np.sin(q/2)**2*u
    a=np.exp(2*u)
    def frozen(t):
        B=4*(t+1)
        return sum(closed(k,t,1)/(B**(2*k+1)) for k in range(4))
    mu=frozen(a)/frozen(1/a)
    R=4*ddu-6*du**2
    # continuum integration by parts predicts 2 integral mu h'^2
    val=np.sum(mu*R)/(2*np.sum(mu*du**2))
    assert np.max(abs(mu-1/a))<1.e-12
    return dict(n=n,amp=amp,ratio=val)
out=[test(n,a) for a in (.3,.9) for n in (64,256,1024,4096)]
# Four distinct rates break the identity, even in the n=0 register.
x=[1,1,1,4]
print(json.dumps(dict(pair_tests=32,curvature=out,unpaired_zero_step=sum(1/u for u in x)/sum(x),
                      target=1/np.sqrt(prod(x))),indent=2))
