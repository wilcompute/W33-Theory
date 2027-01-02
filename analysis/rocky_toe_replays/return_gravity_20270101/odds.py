"""Exchange odds, static scalar and tensor tests. All field normalizations explicit."""
from pathlib import Path
import numpy as np,sympy as s,json
from scipy.optimize import brentq
p=Path(__file__).resolve().parent
x,y=s.symbols('x y')
P=lambda x:(1-x)/2
Q=lambda x:(1+x)/2
N=P(x)/Q(x)
v=P(x)/(4*Q(x)**3)
assert s.simplify(N/v-(1+x)**2)==0
assert s.simplify(P(x)*Q(y)+P(y)*Q(x)-P(x)*Q(x)-P(y)*Q(y)-(x-y)**2/4)==0
assert s.simplify(4*P(x)*Q(x)-(1-x*x))==0
# Geometric waiting and reward, no continuum dynamics assumed.
z=s.symbols('z')
assert s.simplify(s.diff(z/(1-x*z),z).subs(z,1)-1/(1-x)**2)==0
# Fixed spherical boundary current on n(n+1) parallel bonds.
n=np.arange(1,101)
u=.31/n
assert np.allclose(n[:-1]*n[1:]*(u[:-1]-u[1:]),.31)
# rank-2 harmonic jets. Ricci(g)-N^-1 Hess_g(N) rescaled by N for g=f^4 I.
r,h=s.symbols("r h",positive=True)
a,b,c=s.symbols("a b c")
g=s.Matrix([a,b,c])
l=g.dot(g);I=s.eye(3)
d,e,f,j,k=s.symbols('d e f j k')
H=s.Matrix([[d,e,f],[e,j,k],[f,k,-d-j]])
F=1+x
ric=-2*H/F+6*g*g.T/F**2-2*l*I/F**2
hess=s.diff(N,x)*H+s.diff(N,x,2)*g*g.T-2*s.diff(N,x)*(2*g*g.T-l*I)/F
res=x*H-3*g*g.T+l*I
assert (N*ric-hess-2*res/F**2).applyfunc(s.simplify)==s.zeros(3)
assert s.expand(res.trace())==0
def defect(U,V,T):return (U*T-3*V*V.T+V.dot(V)*I).applyfunc(s.simplify)
V=s.Matrix([-h/r**2,0,0]);T=s.diag(2,-1,-1)*h/r**3
assert defect(h/r,V,T)==s.zeros(3)
assert defect(2*h/r,0*V,2*T)==s.diag(8,-4,-4)*h**2/r**4
# conformal action after one integration by parts
assert s.simplify(4*s.diff(F*N,x)*s.diff(F,x)+4)==0
# point source on graph, L u=2 m/K/(1+u)^2. Two distant sources, identical mass.
G0=json.loads((p/'fall.json').read_text())['green0']
def bound(m,G):
    a=brentq(lambda u:u*(1+u)**2-2*m*G,0,1,xtol=1e-15)
    return a,a*a/(2*G)+m*(1-a)/(1+a)
data=[]
for m in (.01,.1,.5):
    u0,E=bound(m,G0)
    g=.0001
    _,Ep=bound(m,G0+g)
    _,Em=bound(m,G0-g)
    ratio=-(Ep-Em)/g/(4*m*m)
    assert abs(ratio-(1+u0)**(-4))<1e-7
    data.append([m,u0,E,ratio])
out=dict(lapse=str(s.series(N.subs(x,-x/2),x,0,5)),speed=str(s.series(v.subs(x,-x/2),x,0,5)),self=data)
print(out)
(p/'odds.json').write_text(json.dumps(out,indent=1)+'\n')
