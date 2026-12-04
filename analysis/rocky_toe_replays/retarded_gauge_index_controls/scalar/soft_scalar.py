"""One-loop scalar mass dressing: relativistic quadrature vs static EFT."""
import mpmath as mp
import sympy as sp

mp.mp.dps=60
mpf=mp.mpf
pi=mp.pi

def f(r):
    return mp.quad(lambda x:(2-x)*mp.log1p((1-x)*(r/x)**2),[0,r,mpf('.1'),1])
def df(r):
    return mp.quad(lambda x:(2-x)*(2*(1-x)*r)/(x*x+(1-x)*r*r),[0,r,mpf('.1'),1])
def static_ratio(r):
    return 2/mp.pi*mp.atan(1/r)
def charge(a,m,mu):
    r=mu/m
    return a**3*m*m/(16*pi*pi)*(2*f(r)-r*df(r))
def fmt(x):return mp.nstr(x,13)
for r in map(mpf,['.05','.01','.001','.0001','.00001']):
    mass=f(r)/(2*pi*r)
    q=(2*f(r)-r*df(r))/(2*pi*r)
    print('r',fmt(r),'pole-shift/full-leading',fmt(mass),'charge/full-leading',fmt(q),
          'static cutoff/full-leading',fmt(static_ratio(r)))
    assert 0<mass<1 and 0<q<1
a,m1,m2,chi,mu,b=sp.symbols('a m1 m2 chi mu b', real=True)
m=lambda x:x*sp.exp(a*chi)
dlog=lambda x:a*a*m(x)*mu/(8*sp.pi)
split=sp.diff(dlog(m1)-dlog(m2),chi)
assert sp.simplify(split.subs(chi,0)-a**3*mu*(m1-m2)/(8*sp.pi))==0
# Ratio is independent of an arbitrary common frame factor exp(b chi).
assert sp.simplify(sp.diff(sp.log(m(m1)*sp.exp(-b*chi))-sp.log(m(m2)*sp.exp(-b*chi)),chi))==0
a,m1,m2=mpf('.1'),mpf('2'),mpf('1')
for mu in map(mpf,['.01','.001','.0001']):
    z=charge(a,m1,mu)-charge(a,m2,mu)
    leading=a**3*mu*(m1-m2)/(8*pi)
    print('mu',fmt(mu),'split (two Yukawa-vertex graph)',fmt(z),
          'leading',fmt(leading),'ratio',fmt(z/leading))
assert abs(z/leading-1)<mpf('.001')
