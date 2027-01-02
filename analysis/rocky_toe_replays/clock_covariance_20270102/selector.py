"""Static reconstruction with unknown clock function. No target field equations."""
import sympy as s,json
from pathlib import Path
p=Path(__file__).parent
u,b,y,z=s.symbols('u b y z')
A=1-u;B=1+u;D=A*B
# gamma=f^4 h, F=D/f^2. Integrated coefficient of |grad u|^2 after multiplying by f^2.
# y=f'/f and z=N'/N. F=N implies 2y=D'/D-z.
res=s.factor(-b-8*s.diff(D,u)*y+8*D*y**2)
eq=s.factor(res.subs(y,(s.diff(D,u)/D-z)/2))
assert s.simplify(eq-(-b+2*D*z*z-2*s.diff(D,u)**2/D))==0
P=s.factor(s.solve(eq,z**2)[0]*D**2)
assert s.simplify(P-(b/2+(4-b/2)*u**2))==0
assert set(s.solve(s.discriminant(P,u),b))=={0,8}
N=A/B
assert s.simplify(eq.subs({z:s.diff(N,u)/N,b:8}))==0
assert s.cancel(D/N-B**2)==0
assert s.factor(N.subs(u,-u)*N)==1
# finite-state reward rates per unit step, stationary distribution from linear algebra
# a three-stage consecutive-run clock is distinct from three independent trials
q=B/2
T=s.Matrix([[1-q,q,0],[1-q,0,q],[1,0,0]])
pi=s.Matrix([[1,q,q*q]])/(1+q+q*q)
assert (pi*T-pi).applyfunc(s.simplify)==s.zeros(1,3)
run=s.factor(pi[2]*q)
assert s.simplify(run-q**3)!=0
# Counterfamily if readout need not be rational. All have reciprocal reversal.
j=b/2+(4-b/2)*u**2
logseries={str(i):str(s.series(-s.sqrt(j.subs(b,i))/D,u,0,5)) for i in (2,8,18)}
# General even two-sample curvature weight 1-c u^2.
r=s.symbols('r',positive=True)
Ds=1-r**2*u**2
Ps=s.factor(b*Ds/2+Ds.diff(u)**2)
assert s.factor(Ps.subs(b,8*r**2)-4*r**2)==0
assert s.simplify(s.diff((1-r*u)/(1+r*u),u)/((1-r*u)/(1+r*u))+2*r/Ds)==0
# relaxing the constant gradient rule permits any power of the odds
counter=s.factor(2*D*(2*N.diff(u)/N)**2-2*D.diff(u)**2/D)
assert s.factor(counter-8)==24/(1-u**2) or s.simplify(counter-8-24/D)==0
# Negative gradient coefficient in h for normalized weights. An extra invariant changes b.
out=dict(relaxed=str(counter),square=str(P),obstruction=str(eq),lapse=str(N),length=str(s.factor(D/N)),renewal= str(run),log_derivative=logseries)
print(out)
(p/'selector.json').write_text(json.dumps(out,indent=1)+'\n')
