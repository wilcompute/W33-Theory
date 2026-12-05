import sympy as s
x,u=s.symbols('chi mu',positive=True)
D=s.Matrix([[x,0],[0,2*x]])
M=s.Matrix([[x,u],[0,2*x]])
A=D.T*D
B=M.T*M
assert A.det()==B.det()==4*x**4
assert s.simplify(s.trace(B.inv()-A.inv())-u**2/(4*x**4))==0
for S,boundary in ((s.Rational(29,3),0),(s.Rational(29,3),1)):
    print("UV response",boundary,"IR response",s.simplify((S*boundary+s.Rational(4,3))/11))
R=s.simplify(s.trace(B.inv())/s.trace(A.inv()))
print("vacuum polarization slope ratio",R)
print("soft derivative log ratio",s.simplify(x*s.diff(R,x)/R))
assert (x*s.diff(R,x)/R).subs({x:10,u:5})==-s.Rational(2,21)
# Equal external vector charges; standard once-subtracted Feynman parameter integrals.
t=s.symbols('t')
assert s.integrate(t**2*(1-t)**2,(t,0,1))==s.Rational(1,30)
assert s.integrate(t**3*(1-t)**3,(t,0,1))/2==s.Rational(1,280)
