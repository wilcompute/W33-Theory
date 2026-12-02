"""Tune the staggered spatial Bianchi symbol to cancel the leading leapfrog dispersion."""
from math import asin,sin,sqrt
from fractions import Fraction as F
dt=F(1,4)
a=(1-dt**2)/6; b=-dt**2/6
# Compare r(k) with r_target=4 sin²(dt|k|/2)/dt² through quartic.
assert a/2-F(1,12)==-dt**2/12  # monomial k_i^4
assert b==-dt**2/6             # monomial k_i² k_j², i<j
assert 1+2*b>0 and dt**2*12*(1+a)**2<4
def w(k,improved):
    s=[sin(x/2) for x in k]
    q=[2*x*(1+float(a)*x*x+float(b)*sum(s[j]**2 for j in range(3) if j!=i)) if improved else 2*x
       for i,x in enumerate(s)]
    return 2*asin(float(dt)*sqrt(sum(x*x for x in q))/2)/float(dt)
print("a,b",a,b)
for u in ((1,0,0),(1,1,1),(1,2,3)):
    d=sqrt(sum(x*x for x in u))
    print("direction",u)
    for p in (.2,.1,.05,.025):
        k=[p*x/d for x in u]
        print(p,*(w(k,on)-p for on in (False,True)))
