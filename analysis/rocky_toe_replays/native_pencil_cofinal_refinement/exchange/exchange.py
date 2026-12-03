import sympy as s
I=s.eye(2); X=s.Matrix([[0,1],[1,0]]); Z=s.diag(1,-1)
a,b,chi,k=s.symbols('a b chi k', real=True)
H=I*a+X*b
d=s.diff(s.exp(k*chi)*H,chi)
assert (d*(s.exp(k*chi)*H).inv()).applyfunc(s.simplify)==k*I
dH=s.exp(k*chi)*(H+chi*X)
alpha=(s.diff(dH,chi)*dH.inv()).applyfunc(s.simplify)
split=s.simplify((alpha[0,1]+alpha[1,0]))
assert s.simplify(split-2*a/(a**2-(b+chi)**2))==0
assert X*dH*X==dH and X*Z*X==-Z
t=s.symbols('t', real=True)
# Total Einstein-frame proper-time phase for rolling chi=v*t
v=s.symbols('v', nonzero=True, real=True)
J=(s.exp(k*v*t)-1)/(k*v)
assert s.simplify(s.diff(J,t)-s.exp(k*v*t))==0
U=s.exp(-s.I*a*J)*(s.cos(b*J)*I-s.I*s.sin(b*J)*X)
assert (s.I*U.diff(t)-s.exp(k*v*t)*H*U).applyfunc(s.simplify)==s.zeros(2)
P=s.sin(b*J)**2
assert (U[1,0]*s.conjugate(U[1,0])-P).simplify()==0
spec={a:2,b:s.Rational(1,2),k:s.Rational(1,3),v:s.Rational(1,5),t:2}
print('fixed common metric: charge matrix = k*I')
print('exact swap-symmetric counterexample: charge splitting at chi=0 =',split.subs(spec).subs(chi,0))
print('roll and conversion: P(B|A) =',P.subs(spec).evalf(12))
# Flat constant chi=0, exact positive-frequency p=0 Klein–Gordon solution.
psi=U.subs(J,t)[:,0]
assert (psi.diff(t,2)+H**2*psi).applyfunc(s.simplify)==s.zeros(2,1)
assert psi.subs(t,0)==s.Matrix([1,0])
assert psi[0].subs(t,s.pi/(2*b)).simplify()==0
assert (psi[1]*s.conjugate(psi[1])).subs(t,s.pi/(2*b)).simplify()==1
print('exact flat positive-frequency KG at zero spatial momentum: full flavor-B conversion')
