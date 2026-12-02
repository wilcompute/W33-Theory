"""Exact spin lift of a four-wedge hinge and noncommuting two-hinge control."""
from fractions import Fraction as Q
from math import acos,sin,cos,pi
from itertools import product

# Use the field Q(sqrt(1-c²)); represent by ordered rational pairs.
def arithmetic(c):
    D=1-c*c
    def F(a=0,b=0):return Q(a),Q(b)
    def add(x,y):return x[0]+y[0],x[1]+y[1]
    def neg(x):return -x[0],-x[1]
    def mul(x,y):return x[0]*y[0]+D*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
    def qmul(u,v):
        w=[F() for _ in range(4)]
        ij={(1,2):3,(2,3):1,(3,1):2}
        for a,b in product(range(4),repeat=2):
            r=mul(u[a],v[b])
            if not a or not b:k=a+b
            elif a==b:k=0;r=neg(r)
            elif (a,b) in ij:k=ij[a,b]
            else:k=ij[b,a];r=neg(r)
            w[k]=add(w[k],r)
        return tuple(w)
    def conj(x):return (x[0],*(neg(e) for e in x[1:]))
    def comm(x,y):return qmul(qmul(qmul(x,y),conj(x)),conj(y))
    return F,add,neg,mul,qmul,conj,comm
for c in (Q(0),Q(1,10),Q(1,100),Q(1,1000),Q(-1,10)):
    F,add,neg,mul,prodq,conj,comm=arithmetic(c)
    z=F(c,1)
    # z represents rotation of the normal plane through one full wedge alpha.
    # Four wedges give z^4; inverse is the positive-deficit holonomy.
    circle=lambda x,y: (x[0]*y[0]-(1-c*c)*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
    z4=circle(circle(z,z),circle(z,z))
    a,b=F(1-2*c*c),F(0,2*c)  # lift chosen continuously to +Id at c=0
    aa,bb=mul(a,a),mul(b,b)
    assert add(aa,bb)==F(1)
    assert add(aa,neg(bb))==F(z4[0])
    assert mul(F(2),mul(a,b))[1]==-z4[1]
    s=(a,b,F(),F());t=(a,F(),b,F())
    assert prodq(s,conj(s))==(F(1),F(),F(),F())
    C=comm(s,t);halftrace=add(F(1),neg(mul(F(2),mul(bb,bb))))
    assert C[0]==halftrace
    # A real rotation fixed basis vector perpendicular to the axis moves by 2|sin(delta/2)|.
    d=2*pi-4*acos(float(c))
    assert abs(cos(d/2)-float(a[0]))<2e-15
    assert abs(sin(d/2)**2-float(bb[0]))<2e-15
    print('c',c,'SO2 cosine',z4[0],'spin scalar',a[0],'spin-flip probability',bb[0],
          'ordered two-hinge commutator half-trace',C[0][0])
    if c==Q(1,10):
        # Finite-order spin eigenvalues would make their rational trace a rational
        # algebraic integer, hence an integer. It is 49/25, so the lift has infinite order.
        assert (2*a[0]).denominator!=1
