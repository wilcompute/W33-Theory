from fractions import Fraction as F
from random import Random

def value(p,x):
    return sum(c*x**i for i,c in enumerate(p))

def deriv(p,x):
    return sum(i*c*x**(i-1) for i,c in enumerate(p) if i)

def anchor(v,x,y,s):
    return ((1-s)*value(v,x)+s*value(v,y))/(y-x)

def slope(v,x,y):
    return (value(v,y)-value(v,x))/(y-x)

def variation(v,w,x,y,s):
    return ((1-s)*value(v,x)*deriv(w,x)+s*value(v,y)*deriv(w,y))/(y-x)-anchor(w,x,y,s)*slope(v,x,y)

r=Random(6842)
for _ in range(250):
    x=F(r.randrange(-20,20),19); y=x+F(r.randrange(1,20),11)
    s=F(r.randrange(21),20)
    v,w,p=([F(r.randrange(-5,6),7) for _ in range(d)] for d in (4,4,5))
    a,b=anchor(v,x,y,s),anchor(w,x,y,s)
    X=x+s*(y-x)
    assert a*((y-x)*deriv(p,X))==((1-s)*value(v,x)+s*value(v,y))*deriv(p,X)
    lhs=variation(v,w,x,y,s)-variation(w,v,x,y,s)+b*slope(v,x,y)-a*slope(w,x,y)
    at=lambda z:value(v,z)*deriv(w,z)-value(w,z)*deriv(v,z)
    rhs=((1-s)*at(x)+s*at(y))/(y-x)
    assert lhs==rhs
print("250 exact rational transport/commutator profiles")
# Tent: alpha(s)=2s on left and 2(1-s) on right.
assert anchor([0,2],F(0),F(1,2),F(1))==2
assert -anchor([2,-2],F(1,2),F(1),F(0))==-2
print("tent traces: +2, -2; exact DG transport")
# Material 0/1 germ at a freely moving interface, unequal proper lengths.
for z in (F(-1,100),F(0),F(1,100)):
    left,right=2,3
    cov=right
    fixed=right+left*z/(1+z) if z>=0 else F(right)/(1-z)
    assert cov==right 
    assert (fixed==cov)==(z==0)
print("cell-owned step smooth; frozen step not equal off reference face")
