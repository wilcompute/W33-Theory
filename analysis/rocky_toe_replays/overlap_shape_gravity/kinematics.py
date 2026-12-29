"""Spin, multiplicity, lapse integrability, scalar uplift and test body responses."""
import sympy as s,json
a,b,p,q,r,u,t,h,w,z,m,k=s.symbols('a b p q r u t h w z m k',real=True)
R=s.Matrix([[s.cos(u),-s.sin(u)],[s.sin(u),s.cos(u)]])
M=R*s.Matrix([[p,q],[q,-p]])*R.T
assert s.trigsimp(M[0,0]-p*s.cos(2*u)+q*s.sin(2*u))==0
assert s.trigsimp(M[0,1]-p*s.sin(2*u)-q*s.cos(2*u))==0
# D_t of 2 w <Y_t,Y_x> minus D_x of w(||Y_t||^2+||Y_x||^2),
# independently in each normal coordinate. h=w', z=action log derivative.
curl=s.expand(2*h*p*q+2*w*((r-z*p)*q+p*u)-2*w*(p*u+q*r))
assert s.expand(curl-2*p*q*(h-w*z))==0
# Null rate of the volume-preserving 3x3 embedding relative to 2x2:
# full logarithmic eigenvalues shift by a p and third eigenvalue by -2 a p.
delta=s.expand(((b+a*p)**2+(2/t-b+a*p)**2+(-2*a*p)**2-b*b-(2/t-b)**2)*t/8)
assert s.simplify(delta.subs(a,s.sqrt(s.Rational(2,3)))-t*p*p/2-s.sqrt(s.Rational(2,3))*p/2)==0
mass2=m*m*s.exp(a*u)+k*k*s.exp(3*a*u)
charge=s.diff(mass2,u)/(2*mass2)
if __name__=='__main__':
    print(json.dumps(dict(spin=2,modes={str(n+2):n*(n+1)//2-1 for n in range(1,9)},
        log_mass_gradient_units_a=[float(charge.subs({m:i,k:j,u:0,a:1})) for i,j in [(1,0),(1,1),(0,1)]]),indent=2))
