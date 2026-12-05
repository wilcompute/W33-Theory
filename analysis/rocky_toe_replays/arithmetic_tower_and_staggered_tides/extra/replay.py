import sympy as s
a,b,v,L,k=s.symbols('a b v L k',positive=True)
D=s.diag(a,b); J=s.Matrix([[0,-1],[1,0]])
G=D+v*k/L*(J*D-D*J); P=s.diag(1,0)
g2=(a-b)**2*k**2*v**2/L**2
assert s.simplify(s.trace(P*G*(s.eye(2)-P)*G)-g2)==0
m1,m2=a*v,b*v
width=s.factor((m2*m2-m1*m1)/(2*m2)*g2*(m1+m2)**2/(8*s.pi*m2**3))
assert s.simplify(v*s.diff(width,v)/width)==2
assert s.simplify(width.subs({a:1,b:2,k:1})-27*v**2/(256*s.pi*L**2))==0
print(width)
