"""Exact symbolic lapse closure and an interaction not fixed by it."""
import sympy as s
import json
X,v,z,b=s.symbols('X v z beta',real=True)
X0=s.Rational(1,2)
Ps=[X, X+b*X**4*(X-X0)**4]
out=[]
for P in Ps:
    Lag=P.subs(X,(v*v-z)/2)
    momentum=s.diff(Lag,v)
    assert s.expand(momentum+2*v*s.diff(Lag,z))==0
    rho=2*X*s.diff(P,X)-P
    cs=s.diff(P,X)/(s.diff(P,X)+2*X*s.diff(P,X,2))
    assert P.subs(X,X0)==rho.subs(X,X0)==X0
    for at in (0,X0):
        assert all(s.diff(P-X,X,j).subs(X,at)==0 for j in range(4))
    assert cs.subs(X,X0)==1 and s.diff(cs,X).subs(X,X0)==0
    d2=s.simplify(s.diff(cs,X,2).subs(X,X0))
    out.append(dict(Legendre_lapse_condition=True,calibration="X=0 and X=1/2",
                    sound_speed_squared_second_derivative=str(d2),
                    held_out=[dict(X=str(x),pressure=str(P.subs({X:x,b:1})),
                                   density=str(rho.subs({X:x,b:1})),
                                   speed_squared=str(cs.subs({X:x,b:1})),
                                   speed_squared_decimal=float(cs.subs({X:x,b:1})))
                              for x in (s.Rational(51,100),s.Rational(11,20),s.Rational(3,5),s.Rational(3,4))]))
assert out[1]['sound_speed_squared_second_derivative']=='-3*beta/2'
# A noncovariant anisotropic comparison with independently prescribed coefficients.
A,B,p=s.symbols('A B p',real=True)
h=A*p*p/2+B*z/2
assert s.expand(2*s.diff(h,p)*s.diff(h,z)-p)==p*A*B-p
print(json.dumps(out,indent=2))
