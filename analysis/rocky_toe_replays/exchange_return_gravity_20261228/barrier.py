"""Symbolic certificate for the positive proper-time obstruction and a tuned edge repair."""
import sympy as s
import json
from shear import moments

t,b=s.symbols("t b",positive=True)
m=2-2*b
v=4-4*b*b-2*b/t
A=t*t*v*b/6
B=t*t*(2*v+4*m*m)*b/12-t*m+s.Rational(1,4)
P=m-t*v
Q=7*b*b-12*b+9
G=Q-16*t*b*(1-b)
assert s.simplify(A+B-P/8+t*G/6)==0
derivative=(G.diff(t)+G.diff(b)*v/2).subs(t,Q/(16*b*(1-b)))
assert s.simplify(derivative-6*(1-b)**2*(b+3)*(7*b*b+6*b-9)/(b*Q))==0
x=s.Rational(7,5)
root=(-3+6*s.sqrt(2))/7
assert 7*root**2+6*root-9==0 or s.simplify(7*root**2+6*root-9)==0
# Series bound for I1(2x)/I0(2x)
def term(j):
    return x**(2*j)/s.factorial(j)**2
N=8
low=sum(term(j)*x/(j+1) for j in range(N))
high=sum(term(j) for j in range(N))+term(N)/(1-(x/(N+1))**2)
assert low/high>root and G.subs({t:x,b:root})>0

def parts(z):
    M,V=moments(z)
    return M,M-z*V,z*z*V*(1-M/2)/6,z*z*(2*V+4*M*M)*(1-M/2)/12-z*M+.25

u,w=parts(.25),parts(2.)
r=-u[1]/w[1]
M0,P0,A0,B0=[(i+r*j)/(1+r) for i,j in zip(u,w)]
c=-4*(A0+B0)/M0
assert r>0 and abs(P0)<1e-12 and A0>0 and 0<c<.5
print(json.dumps(dict(lower_b=float(low/high),turn=float(root),
                 weights=[1/(1+r),r/(1+r)],P=P0,A=A0,B=B0,
                 arithmetic_fraction=2*c,corrected_B=B0+c*M0/4),indent=2))
