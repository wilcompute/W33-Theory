"""Exact scalar checks for the all-toron rectangular Wilson cap homotopy."""
from fractions import Fraction as F
from math import comb
# For all five represented charges, epsilon <= 2*pi*6/256 < .148.
pi_upper=F(22,7)
eps=2*pi_upper*6/256
assert eps<F(148,1000)
# Previous one-plane Wilson operator inequality gives H^2 >=1-5 eps.
g=F(1,2)
assert 1-5*eps>g*g
n=128
x=g/6
tail=1-x*x
p=x*sum(F(comb(2*j,j),4**j)*tail**j for j in range(n+1))
assert p>F(4,5)
# Width factors b=(1-cos)/2 when |sin| is below cutoff.
def bcert(s,up): assert 1-s*s>(1-2*up)**2
bz=F(1,60)
bcert(F(1,4),bz)
assert g-7*bz>F(1,4)
bt=F(1,512)
bcert(F(1,16),bt)
assert F(1,4)-16*bt>F(1,16)
print('epsilon upper',float(eps),'g0 floor',float(g),'sign cap minimum',float(p))
print('all spatial toron chiral gap >=1/4; all 4D whole-toron gap >=1/16')
print('polynomial sign degree',2*n+1)
