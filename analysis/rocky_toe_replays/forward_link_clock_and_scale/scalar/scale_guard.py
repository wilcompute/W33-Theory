"""Common mass scaling vs common canonically normalized coupling."""
import sympy as S
import mpmath as mp

x,K,A,Ap,mu,m1,m2,b,a=S.symbols('x K A Ap mu m1 m2 b a',positive=True)
general = mu*Ap**2/(K*A)*(m1-m2)/(8*S.pi)
assert S.simplify(general.subs({K:Ap**2/b**2,mu:b*A})) == b**3*(m1-m2)/(8*S.pi)
assert S.integrate(2-x,(x,0,1))==S.Rational(3,2)
mp.mp.dps=45
D=mp.mpf
C=(D('.06'),D('.03'))
kap=D('.001')
rscale=D('1.7')
chi=D('2')
def F(r):
    return mp.quad(lambda x:(2-x)*mp.log1p((1-x)*(r/x)**2),[0,r,D('.1'),1])
fixed_split=3*(C[0]**2-C[1]**2)/(16*mp.pi**2*chi)
def bubble(C,chi,scale):
    M=C*chi
    return C**2/(16*mp.pi**2)*mp.quad(lambda x:
        (2-x)*mp.log((M*M*x*x+kap**2*chi**2*(1-x))/scale**2),[0,D('.02'),D('.1'),1])
fixed=mp.diff(lambda t:bubble(C[0],t,rscale)-bubble(C[1],t,rscale),chi)
covar=mp.diff(lambda t:bubble(C[0],t,rscale*t)-bubble(C[1],t,rscale*t),chi)
assert abs(fixed-fixed_split)<D('1e-40') and abs(covar)<D('1e-40')
print('fixed subtraction split',mp.nstr(fixed,18))
print('co-scaling subtraction bubble split',mp.nstr(covar,18))
print('analytic fixed subtraction split',mp.nstr(fixed_split,18))
m1,m2=D('2'),D('1')
a,k,chi=D('.1'),D('.001'),D('.4')
def exp_bubble(m,t):
    A=mp.exp(a*t)
    y=a*m*A
    return y*y/(16*mp.pi**2)*F(k/m)
diff=mp.diff(lambda t:exp_bubble(m1,t)-exp_bubble(m2,t),chi)
A=mp.exp(a*chi)
IR=2*a**3*k*A**2*(m1-m2)/(8*mp.pi)
assert abs(diff/IR-1)<D('.01')
print('exponential common scale, subtracted two-vertex split',mp.nstr(diff,18))
print('exponential common scale, leading IR split',mp.nstr(IR,18))
print('exact / leading',mp.nstr(diff/IR,18))
