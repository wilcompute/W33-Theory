"""Necessary amplitude bound on a rank-two face with unit spectator, allowing its determinant to vary."""
import sympy as s,json
b=s.symbols('b',positive=True)
t,r=s.symbols('t r',positive=True)
# r=|x|^2 in nine dimensions, the time coordinate is t.
def box(f):return s.diff(f,t,2)-18*s.diff(f,r)-4*r*s.diff(f,r,2)
def at(f):return s.simplify(f.subs({t:1,r:0}))
f=(t*t-r)**(-b)
ops=[lambda x:x,lambda x:-s.diff(x,t),box]
M=s.Matrix(3,3,lambda i,j:at(ops[i](ops[j](f))))
q=s.factor(M[2,2]-(M[2:,:2]*M[:2,:2].inv()*M[:2,2:])[0])
assert s.simplify(q-80*b*(b-4))==0
print(json.dumps(dict(schur=str(q),amplitude_power_tests={str(i):int(q.subs(b,s.Rational(i,2))) for i in range(1,9)}),indent=2))
