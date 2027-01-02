"""Local rescaling test for mixed exchange statistics, plus a microscopic shell audit."""
from pathlib import Path
import sympy as s,numpy as np,json
p=Path(__file__).parent
d,m,w,b=s.symbols('d m w b')
# h'=exp(2 sigma)h and both rates scale by exp(-w sigma)
# equality of measured squared length and mixed kinetic density
pairs=[(i,j) for i in range(2,20) for j in range(1,20) if (i-2)*(j-1)==2]
assert pairs==[(3,3),(4,2)]
# Local residual for normalized A B R + b grad A grad B after IBP
cross=2*(d-1)-b*w
square=b*w**2-(d-1)*(d-2)
coef=s.solve(cross.subs(w,(d-2)/2),b)[0]
assert s.simplify(square.subs({b:coef,w:(d-2)/2}))==0
assert coef.subs(d,3)==8
# Check inhomogeneous conformal chart h=F^4 delta, rates a/F,c/F
x=s.symbols("x")
F,a,c=[s.Function(t)(x) for t in "Fac"]
expr=-8*F*F.diff(x,2)*(a/F)*(c/F)+b*F**2*(a/F).diff(x)*(c/F).diff(x)
assert s.simplify(expr.subs(b,8)-8*a.diff(x)*c.diff(x)+8*(a*c*F.diff(x)/F).diff(x))==0
# Harmonic volume factor from small geodesic spheres, d=3.
# Radius epsilon, radial volume Jacobian J=(sin eps / eps)^2 on the unit sphere.
# normalized action 2d*(I-mean[J^eta neighbor])/eps^2
eta=s.symbols('eta')
J=(s.sin(x)/x)**2
err=s.series(6*(1-J**eta)/x**2,x,0,5).removeO().expand()
assert s.solve(err.coeff(x,0)-s.Rational(6,8),eta)==[s.Rational(3,8)]
# In general average J=1-R eps²/(6d) hence coefficient eta/3
rows=[]
for e in [.4,.2,.1,.05,.025]:
    j=(np.sin(e)/e)**2
    rows.append([e]+[float(6*(1-j**power)/e**2) for power in [0,1,3/8]])
assert abs(rows[-1][-1]-.75)<1e-4
# Counterexample if mixed bilinearity is dropped
A,B,G,H=s.symbols('A B G H',positive=True)
r,t=s.symbols('r t',positive=True)
def extra(A,B,G,H):return (A*H-B*G)**2/(A*B)
assert s.simplify(extra(r*A,r*B,r*G+A*t,r*H+B*t)-r**2*extra(A,B,G,H))==0
out=dict(allowed=pairs,ratio=str(coef),shell=rows,series=str(err))
print(out)
(p/'weights.json').write_text(json.dumps(out,indent=1)+'\n')
