"""One-loop heavy scalar threshold in a common Jordan metric (SymPy)."""
import sympy as s
x,a,b,M,mu,m,L=s.symbols('chi a b M mu m L',real=True)
X=s.exp(2*b*x)*M**2
A=s.exp(a*x)
def jordan(X,h):
    return m**2+L*X*(s.log(X/h**2)-1)
metric=A**2*jordan(M**2,mu)
fixed=A**2*jordan(M**2,mu/A)
restore=-2*a*x*L*A**2*M**2
assert s.simplify(s.expand_log(fixed+restore-metric,force=True))==0
assert s.simplify(s.diff(metric,x)/(2*metric)-a)==0
nonmetric=A*A*jordan(X,mu)
gap=s.simplify(s.diff(nonmetric,x)/(2*nonmetric)-a)
assert s.simplify(gap-b*L*X*s.log(X/mu**2)/jordan(X,mu))==0
# Local counterterm c(chi;mu) vanishing at mu_U cancels scale derivatives.
U=s.Symbol('mu_U',positive=True)
ct=2*L*X*s.log(mu/U)
assert s.simplify(mu*s.diff(jordan(X,mu)+ct,mu))==0
assert s.simplify(s.expand_log(jordan(X,mu)+ct-jordan(X,U),force=True))==0
# Leading curvature threshold from heat-kernel a1 shift.
R,xi=s.symbols('R xi',real=True)
assert s.simplify(s.diff(jordan(M**2+(xi-s.Rational(1,6))*R,mu),R).subs(R,0)-L*(xi-s.Rational(1,6))*s.log(M**2/mu**2))==0
print('matched metric charge = a for arbitrary portal couplings')
print('fixed-E scale apparent split canceled by -2*a*chi*L*A^2*M^2')
vals={x:0,a:s.Rational(1,10),b:s.Rational(1,5),M:5,U:10}
prod=lambda f,ss:s.N(f.subs(vals).subs(ss))
charge=s.diff(A*A*(jordan(X,mu)+ct),x)/(2*A*A*(jordan(X,mu)+ct))
ms=[{m:1,L:s.Rational(1,1000)},{m:2,L:s.Rational(3,1000)}]
for mm in (5,10,20):
    Q=[prod(charge,z|{mu:mm}) for z in ms]
    print('violated-metric example, matched at mu_U=10; mu=',mm,'charges=',Q,'split=',Q[0]-Q[1])
