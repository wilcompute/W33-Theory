"""Tick-variance falsifier by independent summation over common and private counts."""
from math import exp, sin, cos, log
from cmath import exp as cexp
import json

def direct(lam, theta):
    # ∑ P(N=n)e^{i n θ}; no use of the characteristic-function expression.
    p=exp(-lam); p_sum=p; a=p
    for n in range(1,160):
        p*=lam/n
        p_sum+=p
        a+=p*complex(cos(n*theta),sin(n*theta))
    assert abs(p_sum-1)<2e-14
    return a
def analytic(lam,theta):return cexp(lam*(cexp(1j*theta)-1))
def ch(lc,l1,l2,s,t,formula):return formula(lc,s+t)*formula(l1,s)*formula(l2,t)

res=[]
for theta in (.02,.11,.25,.5,.91,1.17):
    n=20
    for f in (0,.25,.5,.75,1):
        lc=n*f;lp=n*(1-f)
        for s,t in ((theta,0),(0,theta),(theta,-theta),(theta,theta),(theta,-.7*theta)):
            assert abs(ch(lc,lp,lp,s,t,direct)-ch(lc,lp,lp,s,t,analytic))<2e-14
        g=abs(ch(lc,lp,lp,theta,0,direct))
        gm=abs(ch(lc,lp,lp,theta,-theta,direct))
        gp=abs(ch(lc,lp,lp,theta,theta,direct))
        # Not a small-step approximation. Populations and each single-clock marginal match.
        estimated=1-log(gm)/(2*log(g))
        assert abs(estimated-f)<1e-11
        assert abs(gp-g**(2+2*f*cos(theta)))<2e-14
        if theta==.25:res.append(dict(common_fraction=f,single=g,difference=gm,sum=gp,
                                     recovered_common_fraction=estimated))
print(json.dumps(dict(theta=.25,mean_ticks=20,cases=res),indent=2))
