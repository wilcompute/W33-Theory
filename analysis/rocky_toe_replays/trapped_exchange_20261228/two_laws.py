"""Two alternating spinors, symmetric edge tensors, no uniform solution."""
import sympy as s,json
z,w=s.symbols('z w')
def u(t):return s.Matrix([1-t*t,s.I*(1+t*t),-2*t])
def link(J):return s.expand((u(z).T*J*u(w))[0])
a,b,c=map(link,[s.diag(1,2,4),s.Matrix([[2,1,3],[1,3,1],[3,1,6]]),s.diag(2,7,3)])
r=s.resultant(a,b,w)
assert s.degree(r,z)==8 and s.degree(s.gcd(r,s.diff(r,z)),z)==0
assert s.degree(a.subs(w,z),z)==4 and s.gcd(a.subs(w,z),b.subs(w,z))==1
# no pair with w infinite or with a third constraint
assert s.gcd(a.coeff(w,2),b.coeff(w,2))==1
assert s.degree(s.gcd(r,s.resultant(a,c,w)),z)==0
print(json.dumps(dict(resultant=str(r),ordered_pairs=8,uniform=0,third_law_pairs=0),indent=2))
