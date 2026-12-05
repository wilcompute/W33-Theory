from fractions import Fraction as F
import sympy as s
import json
x,h=s.symbols("x h", positive=True)
hat=1-x/h
assert s.integrate(2*hat,(x,0,h))==h
assert s.integrate(2*x*x*hat,(x,0,h))/h==h*h/6
assert s.integrate(2*hat*hat,(x,0,h))/h==F(2,3)
cross=s.integrate((x/h)*hat,(x,0,h))/h
assert cross==F(1,6)
c=s.symbols("c")
assert s.simplify(F(2,3)+2*cross*c-(1-(1-c)/3))==0
l=s.symbols("L",positive=True)
g=l**(-s.Rational(1,2)); delta=l**-5
assert s.simplify(delta**2*l**7/g**4)==1/l
assert s.simplify(delta**2*l**7)==l**-3
print(json.dumps(dict(hat_second_moment="delta^2/6",mass_overlap="1/6",
                      explicit_scaling="g=L^(-1/2), K=L^5",
                      normalized_electric_power_error="L^(-1)",
                      normalized_magnetic_power_error="L^(-3)"),indent=2))
