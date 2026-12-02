"""Exact staggered Leibniz and associator tests, no dependencies."""
from fractions import Fraction as F
from itertools import product
m=lambda x,y:(x+y)/F(2)
for f0,f1,g0,g1,u in product(range(-2,3),repeat=5):
    df,dg=f1-f0,g1-g0
    assert f1*g1-f0*g0==df*m(g0,g1)+m(f0,f1)*dg
    assert m(f0,f1)*m(g0,g1)*u-m(f0*g0,f1*g1)*u==-F(df*dg*u,4)
print("3125 exact edge tests: staggered midpoint Leibniz; associator = -(df)(dg)u/4.")
print("Example f=g=(0,1), u=1: two bracketings are 1/4 and 1/2.")
