"""Rational Taylor intervals for the unique positive turning point."""
from fractions import Fraction as F
from math import factorial
def exp_bounds(t):
    s=sum(t**k/factorial(k) for k in range(25))
    return s,s+t**25/factorial(25)/(1-t/26)
def test():
    a,b=F(1505534,10**6),F(1505535,10**6)
    f=lambda x:(x-1/x)/2-(x-1)/(x+1)
    assert f(exp_bounds(a)[1])<a and f(exp_bounds(b)[0])>b
    x=exp_bounds(b)[1]
    h=a/(1-2/(x+1/x))
    c2=F(27,16)*F(7,1800)
    penalty=1+c2/(3*(1-c2))
    lower2=h*h*F(16,27)*F(225,224)/penalty**2
    assert lower2>4
    return dict(critical_t=[float(a),float(b)],ratio_lower_sq=float(lower2),
       asymptotic_factor=float(h)*4/(3*3**.5),growth=(1800/7)**.5)
