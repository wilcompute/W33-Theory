"""Anisotropic far-field acoustic Coulomb term with smooth low-momentum cutoff."""
import numpy as np
from scipy.special import erf
import sympy as s
import json
from a15_dispersion import B,band
def main():
    x,y,z=s.symbols('x y z',real=True);r=s.sqrt(x*x+y*y+z*z)
    d4=sum(s.diff(r,v,4) for v in [x,y,z])
    assert s.simplify(d4-(9/r**3-15*(x**4+y**4+z**4)/r**7))==0
    D=3/4; B4=-1/1024
    # Smooth Gaussian cutoff: exact inverse transforms of k^-2 and k^-4, then four derivatives.
    # F^-1 exp(-k²/(4α²))/k² = erf(αr)/(4πr).
    # ∇² F4 = -F2; radial solution regular at zero, additive constant irrelevant.
    # F4= -[(r+1/(2α²r))erf(αr)+exp(-α²r²)/(α√π)]/(8π)
    rr,al=s.symbols('r alpha',positive=True)
    F2=s.erf(al*rr)/(4*s.pi*rr)
    F4=-((rr+1/(2*al**2*rr))*s.erf(al*rr)+s.exp(-al**2*rr**2)/(al*s.sqrt(s.pi)))/(8*s.pi)
    assert s.simplify(s.diff(F4,rr,2)+2/rr*s.diff(F4,rr)+F2)==0
    # sum_i ∂_i⁴ f(r)=S4 f''''+(6-6S4) f'''/r+(-9+15S4) f''/r²+(9-15S4) f'/r³
    S4=s.symbols('S4')
    expr=S4*s.diff(F4,rr,4)+(6-6*S4)*s.diff(F4,rr,3)/rr+(-9+15*S4)*s.diff(F4,rr,2)/rr**2+(9-15*S4)*s.diff(F4,rr)/rr**3
    # Correct coefficient f''' term: sum_i 6 n_i²(1−n_i²)=6(1−S4), yes
    calc=s.lambdify((rr,al,S4),expr,modules='numpy')
    tests=[]
    for R in [2,4,8,16,32,64]:
        ga=-B4/D**2*calc(R,.75,1)
        gc=-B4/D**2*calc(R,.75,1/3)
        # asymptotic difference, scaled by leading Coulomb
        pred=-5*B4/D
        scaled=(ga-gc)*(4*np.pi*D*R)*R**2
        tests.append(dict(r=R,scaled_relative_axis_corner=float(scaled),asymptote=pred))
    assert abs(tests[-1]['scaled_relative_axis_corner']/pred-1)<.002
    print(json.dumps(dict(exact_symbolic_radial_checks=2,base_B4=B4,relative_coefficient=-5*B4/D,tests=tests),indent=2))
if __name__=='__main__':main()
