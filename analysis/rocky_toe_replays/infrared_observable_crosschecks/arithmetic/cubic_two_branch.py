"""Cubic invariant two-channel stiffness, exact symbolic and finite-grid checks."""
from itertools import product
from math import lcm
import sympy as s
u,v,w=s.symbols("u v w")
e1=u+v+w; e2=u*v+u*w+v*w; e3=u*v*w
def checkmod(p):
    return s.Poly(p,u,v,modulus=3).is_zero
assert checkmod(e2.subs(w,-u-v)+(u-v)**2)
for j in (1,3,5):
    h=e3**2+2*e2**j
    assert checkmod(h.subs(w,-u-v)-(e3.subs(w,-u-v)**2+(u-v)**(2*j)))
    assert all(s.expand(h-h.xreplace({u:x,v:y,w:z}))==0 for x,y,z in ((v,w,u),(w,v,u)))
    print("index",j,"maximum coordinate reach",max(j,2),"first branch split order",min(12,4*j))
A=s.Matrix([[0,-2],[1,4]])
G=s.Matrix([[2,4],[4,12]])
assert G.det()==8 and (G*A).is_symmetric()
assert all((a*a-4*a+2)%3 for a in range(3))
# Prime power lift retains odd cyclotomic order.
for ell,d in ((13,3),(23,11),(11,5),(37,18)):
    assert s.n_order(3,ell)==d
    print("prime",ell,"order",d,"odd",bool(d%2),"3^d mod ell²",pow(3,d,ell*ell))
for sides in ((13,23,2),(2*13**2,11**3,23**2),(8,8,8)):
    n=lcm(*sides);d=int(s.n_order(3,n))
    print("rectangular periods",sides,"splitting degree",d,"guaranteed",bool(d%2))
# F9 failure witnesses: represent a+b*i, i^2 = -1; alpha=2+i.
def mul(x,y):
    a,b=x;c,d=y
    return (a*c-b*d)%3,(a*d+b*c)%3
def add(x,y):return tuple((a+b)%3 for a,b in zip(x,y))
def neg(x):return tuple(-i%3 for i in x)
def power(x,n):
    z=(1,0)
    for _ in range(n):z=mul(z,x)
    return z
F=[t for t in product(range(3),repeat=2) if t!=(0,0)]
for j,n in product((1,3),(2,4,8)):
    T=[z for z in F if power(z,n)==(1,0)]
    ls={z:add((2,0),neg(add(z,power(z,7)))) for z in T}
    bad=[]
    for t in product(T,repeat=3):
        a,b,c=map(ls.get,t)
        E1=add(a,add(b,c))
        E2=add(mul(a,b),add(mul(a,c),mul(b,c)))
        E3=mul(a,mul(b,c))
        hh=add(power(E3,2),mul((2,0),power(E2,j)))
        if t!=((1,0),)*3 and add(E1,mul((2,1),hh))==(0,0):bad.append(t)
    print("index",j,"side",n,"one-factor spurious points",len(bad),"first",bad[:1])
    if n==8: assert bad
