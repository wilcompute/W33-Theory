"""Symbolic compression on the domain wall for an arbitrary allowed profile."""
import sympy as s
I=s.I
A=s.Matrix([[0,1,1,1],[-1,0,1,-1],[-1,-1,0,1],[-1,1,-1,0]])
X=[s.diag(*row) for row in [(1,1,-1,-1),(1,-1,1,-1),(1,-1,-1,1)]]
E=[I*(A+D*A*D)/2 for D in X]
B=(E[1]+E[2])/s.sqrt(2)
T=(E[1]-E[2])/s.sqrt(2)
e=s.Matrix([[1,1],[-I,I],[0,0],[0,0]])/s.sqrt(2)
f=B*e
S=s.diag(1,-1)
t,r,u,v=s.symbols('t r u v',positive=True)
def coin(t):return (2*t*E[0]+(1-t*t)*B)/(1+t*t)
Z=e*u-f*S*t*v
Y=e*S*t*v+f*u
O=e*S*t*v+f*v
assert (coin(r)*Z-Y).subs(v,r*u/t).applyfunc(s.simplify)==s.zeros(4,2)
assert (coin(t)*O-e*v+f*S*t*v).applyfunc(s.simplify)==s.zeros(4,2)
def compress(M):
    def avg(z):
        z=s.expand(z)
        assert z.coeff(u,1).coeff(v,1)==0
        return s.factor((z.coeff(u,2)+z.coeff(v,2))/(2*(1+t*t)))
    return M.applyfunc(avg)
V=[compress(Z.H*D*Z+O.H*D*O) for D in X[1:]]+[compress(I*Y.H*T*Z)]
G=s.Matrix(3,3,lambda i,j:s.factor(s.trace(V[i]*V[j])/2))
assert G==s.diag((1-t*t)**2/(2*(1+t*t)**2),(1-t*t)**2/(2*(1+t*t)**2),s.Rational(1,4)) or (G-s.diag(*([(1-t*t)**2/(2*(1+t*t)**2)]*2+[s.Rational(1,4)]))).applyfunc(s.simplify)==s.zeros(3)
print(G,s.factor(s.trace(V[0]*V[1]*V[2])/(2*I)))
